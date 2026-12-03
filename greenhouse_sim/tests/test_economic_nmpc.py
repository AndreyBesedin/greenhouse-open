"""The published economic controller (P25.9, decision 0081): its rule
layer's levels on a hand-made series, worked out by hand, its reference
test; its moist air as the simulator's; its house model settling where its
heat balances; its prices the benchmark's; and its house model fitted on
the benchmark's tuning conditions.

With its solver, the optional extra `greenhouse-sim[nmpc]` (in the
workspace, `uv sync --all-packages --extra nmpc`), run by hand and skipped
without it: its optimiser on three cases whose best lines are
worked out by hand, each within a tolerance stated before it; its solver
on one thread; and a short run as the first benchmark's oracle reference,
within its compute budget, scored, and replayed to its digest."""

import hashlib
import itertools
import json
import math
from collections.abc import Callable
from datetime import datetime
from importlib.resources import files
from pathlib import Path
from typing import Final

import pytest
from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup
from greenhouse_protocol.benchmark import (
    EpisodeScores,
    FromInstrument,
    FromMeasures,
    packaged_measure,
)
from greenhouse_protocol.budget import OBSERVATIONS_ONLY, InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.gateway import GatewayLimits
from greenhouse_protocol.contracts.policy import Decision, Delivery, Revise
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.outcome import RAN, OutcomeStatus
from greenhouse_protocol.plan import Principal, PrincipalKind
from pydantic import JsonValue

from greenhouse_sim.baselines import provenance
from greenhouse_sim.baselines.economic_nmpc import (
    UNBOUNDED,
    Air,
    Bound,
    EconomicNmpc,
    EconomicNmpcSettings,
    FittedOn,
    HouseModel,
    Lines,
    RuleLayer,
    Solve,
    Weather,
    humidity_ratio_g_kg,
    relative_humidity_pct,
)
from greenhouse_sim.baselines.economic_nmpc_problem import LinesProblem, casadi_openblas
from greenhouse_sim.benchmarks import packaged_benchmark
from greenhouse_sim.climate import psychrometrics

FIRST: Final = packaged_benchmark("climate-spring", 1)
HOUSE_MODEL: Final = Path(str(files("greenhouse_sim.baselines") / "economic_nmpc.house.v1.json"))
RULES: Final = RuleLayer()


# Its rule layer, on a hand-made series, each level worked out by hand. The
# paper's smoothed proportional band (its eq. 3) gives, at d beyond its
# line into its band of ρ, a share 1 / (1 + 100^(1 − 2d/ρ)) of full: 1/101
# at the line, a half at half a band, 100/101 at a full band. The vents
# take the smooth maximum of what the temperature and the humidity each ask
# for, in the paper's units of 7.5 at most, ln(e^a + e^b − 1) (its eq. 6),
# as a share of 7.5, and at most fully open. Its lines: heating at 18 °C,
# ventilation at 24 °C, humidity at 85 %.
LINES: Final = Lines(18.0, 24.0, 85.0)
# The readings (°C, %), and the heater's and the vents' levels at them, to
# be worked out by the formulas above; and those of the levels that are
# round numbers by hand, the heater's and the vents' in turn.
SERIES: Final = (
    ((19.0, 60.0), (0.002150, None)),
    ((18.0, 60.0), (1 / 101, None)),
    ((15.0, 60.0), (0.5, None)),
    ((12.0, 60.0), (100 / 101, None)),
    ((24.0, 60.0), (None, 1 / 101)),
    ((26.5, 60.0), (None, 0.5)),
    ((29.0, 60.0), (None, 100 / 101)),
    ((20.0, 92.5), (None, 0.5)),
    ((26.5, 92.5), (None, math.log(2 * math.exp(3.75) - 1) / 7.5)),
    ((35.0, 110.0), (None, 1.0)),
)
# Stated before: each level to 1e-9 of the formulas' value, and those round
# by hand to 1e-6 (0.002150 is given to its sixth decimal).
LEVEL_TOLERANCE: Final = 1e-9
ROUND_TOLERANCE: Final = 1e-6


def _share(beyond: float, band: float) -> float:
    return float(1 / (1 + 100 ** (1 - 2 * beyond / band)))


def test_its_rule_layer_gives_its_levels_on_a_hand_made_series() -> None:
    """The heater rises as the air falls below its heating line, and the
    vents as it rises above its ventilation line or its humidity above its
    humidity line, the larger of the two by a smooth maximum: the levels
    worked out by hand. Both asking at half, eq. 6 gives ln(2e^3.75 − 1)
    of 7.5; both at full, it would give 7.5 + ln 2, capped at fully open."""
    for (temperature, humidity), (heater, vents) in SERIES:
        heats = _share(LINES.heating_c - temperature, 6.0)
        asked = (_share(temperature - LINES.venting_c, 5.0), _share(humidity - 85.0, 15.0))
        opens = min(math.log(sum(math.exp(7.5 * a) for a in asked) - 1) / 7.5, 1.0)
        assert RULES.heater_level(temperature, LINES) == pytest.approx(heats, abs=LEVEL_TOLERANCE)
        assert RULES.vent_level(temperature, humidity, LINES) == pytest.approx(
            opens, abs=LEVEL_TOLERANCE
        )
        for level, by_hand in ((heats, heater), (opens, vents)):
            if by_hand is not None:
                assert level == pytest.approx(by_hand, abs=ROUND_TOLERANCE)


def test_its_moist_air_is_the_simulators() -> None:
    """Buck's saturation, at standard atmospheric pressure, as the
    simulator's psychrometrics carry the house's air."""
    for temperature in (-5.0, 5.0, 15.0, 25.0, 35.0):
        for relative in (20.0, 60.0, 95.0):
            ratio = float(psychrometrics.humidity_ratio_g_kg(temperature, relative))
            assert humidity_ratio_g_kg(temperature, relative) == pytest.approx(ratio, rel=1e-12)
            assert relative_humidity_pct(temperature, ratio) == pytest.approx(relative, rel=1e-12)


def _toy(**changed: float) -> HouseModel:
    """A house worked out by hand: 300 m² of glass at 5 W/m²K in any wind,
    1500 W/K; no leaks; 100 m² of floor and 500 m³ of air at 1200 J/m³K; a
    30 kW heater; one vent 2 m by 0.5 m swinging to 45°, exchanging 0.5 m³/s
    per m² of aperture for each m/s of wind and nothing by the stack; half
    the global radiation on its floor heating its air."""
    fields: dict[str, object] = {
        "name": "toy",
        "version": 1,
        "description": "A house worked out by hand.",
        "fitted_on": FittedOn(
            benchmark="none",
            benchmark_version=1,
            seeds=(),
            days=1.0,
            levels="none",
            script="none",
        ),
        "floor_m2": 100.0,
        "air_heat_capacity_j_m3_k": 1200.0,
        "glass_inner_resistance_m2k_w": 0.0,
        "film_still_w_m2k": 5.0,
        "film_per_wind_w_m2k": 0.0,
        "vent_count": 1,
        "vent_width_m": 2.0,
        "vent_height_m": 0.5,
        "vent_largest_angle_rad": math.pi / 4,
        "smooth_k": 0.1,
        "smooth_m_s": 1e-6,
        "air_volume_m3": 500.0,
        "heater_w": 30000.0,
        "glass_m2": 300.0,
        "leak_per_h": 0.0,
        "leak_per_h_per_m_s": 0.0,
        "vent_stack": 0.0,
        "vent_wind": 0.5,
        "sun_share": 0.5,
    }
    return HouseModel.model_validate(fields | changed)


TOY: Final = _toy()
# Its glass's conductance, W/K, and its air's heat capacity, J/m³K.
CONDUCTANCE_W_K: Final = 1500.0
HEAT_CAPACITY: Final = 1200.0


def test_its_house_model_settles_where_its_heat_balances() -> None:
    """Held long enough, the air settles at the outside's temperature and
    the heat given over the conductance, and its water at the outside's; a
    vent's aperture is a top-hung vent's, the gap at its free edge and the
    triangles at its sides."""
    weather = Weather(temperature_c=5.0, humidity_g_kg=4.0, wind_m_s=2.0, radiation_w_m2=100.0)
    air = Air(16.0, 8.0)
    for _ in range(600):
        air = TOY.step(air, 0.4, 0.5, weather, duration_s=60.0)
    angle = 0.5 * math.pi / 4
    aperture = 2.0 * 2 * 0.5 * math.sin(angle / 2) + 0.5**2 * math.sin(angle)
    exchange = CONDUCTANCE_W_K / HEAT_CAPACITY + aperture * 0.5 * 2.0
    heat = 0.4 * 30000.0 + 0.5 * 100.0 * 100.0
    assert TOY.aperture_m2(0.5) == pytest.approx(aperture, rel=1e-12)
    assert air.temperature_c == pytest.approx(5.0 + heat / (HEAT_CAPACITY * exchange), rel=1e-6)
    assert air.humidity_g_kg == pytest.approx(4.0, rel=1e-6)


def test_its_prices_are_its_benchmarks() -> None:
    """Its settings price the heat as the first benchmark does, and each
    goal the benchmark's priced score weighs at the penalty it weighs it
    at."""
    settings = EconomicNmpcSettings(house_model=str(HOUSE_MODEL))
    priced = packaged_measure("priced-score", 1)
    assert isinstance(priced.source, FromMeasures)
    prices = FIRST.price_values()
    penalties = {}
    heat = None
    for term in priced.source.terms:
        measure = packaged_measure(term.measure.name, term.measure.version)
        if measure.goal is None:
            assert isinstance(measure.source, FromInstrument)
            heat = prices[term.price]
        else:
            penalties[measure.goal] = prices[term.price]
    assert settings.heat_eur_mj == heat
    assert settings.penalties_eur_m2 == penalties
    by_name = {p.name: p.value for p in provenance("economic_nmpc").parameters}
    assert by_name["heat_eur_mj"] == heat
    assert {goal: by_name[f"penalty_{goal.replace('-', '_')}"] for goal in penalties} == penalties


def test_its_house_model_is_fitted_on_the_benchmarks_tuning_conditions() -> None:
    """Its packaged house model names the benchmark and the tuning seeds it
    was fitted on, the whole house it stands for, and its error on each,
    fitted with it and without it, against the sensors and the true air:
    under a kelvin and a few percent over 6 hours."""
    model = HouseModel.model_validate_json(HOUSE_MODEL.read_text(encoding="utf-8"))
    fitted_on = model.fitted_on
    assert (fitted_on.benchmark, fitted_on.benchmark_version) == (FIRST.name, FIRST.version)
    assert fitted_on.seeds == tuple(c.seed for c in FIRST.conditions.tuning)
    assert fitted_on.days * 86400.0 == FIRST.episodes.end_s
    assert model.house_air == next(m.model for m in FIRST.scenario.models if m.part == "house_air")
    reported = {(e.seed, e.fitted_with, e.against) for e in model.errors}
    assert reported == {
        (seed, fitted_with, against)
        for seed in fitted_on.seeds
        for fitted_with in (True, False)
        for against in ("sensors", "air")
    }
    assert all(e.temperature_k < 1.0 and e.humidity_pct < 3.0 for e in model.errors)


PRINCIPAL: Final = Principal(kind=PrincipalKind.POLICY, id="nmpc")


def _context() -> CapabilityContext:
    return CapabilityContext(
        run_id="run",
        epoch=0,
        greenhouse_id="house",
        principal=PRINCIPAL,
        sources=(),
        devices=(),
        targets=(),
        crops=(),
        limits=GatewayLimits(max_actions=10, max_occurrences=10),
        grants=(),
    )


def test_it_takes_no_seed_and_starts_only_with_the_weather_to_come() -> None:
    settings: dict[str, JsonValue] = {"house_model": str(HOUSE_MODEL)}
    with pytest.raises(ValueError, match="no seed"):
        EconomicNmpc(settings, 1)
    with pytest.raises(ValueError, match="given the weather to come"):
        EconomicNmpc(settings, None).start(_context(), OBSERVATIONS_ONLY)
    with pytest.raises(ValueError, match="whole number of its decisions"):
        EconomicNmpcSettings(house_model="model.json", decide_every_s=70.0)


# Its optimiser, on cases whose best lines are worked out by hand, on the toy
# house. With no heat stored but the air's, the closed loop settles where
# the rule's level balances the loss: h* = G (T − T_out) / P, and the
# heating line that gives h* at T is T + ρ/2 + ρ / (2 ln 100) ln(h* / (1 −
# h*)) (its eq. 3, inverted).

# Stated before: every line within 1e-3 K of its hand value; the cost within
# 1e-4 of it, relatively; a level held off within 1e-4 of 0, 3 W of the
# toy's heater, as an interior point stops short of a share's flat tail; the
# air within 0.01 K of a bound it is held at.
LINE_TOLERANCE_K: Final = 1e-3
COST_TOLERANCE: Final = 1e-4
OFF_TOLERANCE: Final = 1e-4
AIR_TOLERANCE_K: Final = 0.01
NO_MOVES: Final = (0.0, 0.0, 0.0)


def _heating_line(outside_c: float, at_c: float) -> tuple[float, float]:
    level = CONDUCTANCE_W_K * (at_c - outside_c) / 30000.0
    band = RULES.heating_band_k
    return level, at_c + band / 2 + band / (2 * math.log(100)) * math.log(level / (1 - level))


def _problem(moves: tuple[float, float, float] | None = None) -> LinesProblem:
    pytest.importorskip("casadi")
    settings = EconomicNmpcSettings(house_model="toy.json")
    if moves is not None:
        settings = settings.model_copy(update={"paper_move_weights": moves})
    return LinesProblem(TOY, settings)


def _given(
    weathers: list[Weather], temperature: Bound, humidity: Bound, lines: Lines, start_c: float
) -> Solve:
    settings = EconomicNmpcSettings(house_model="toy.json")
    decisions = settings.horizon_steps * settings.substeps
    return Solve(
        air=Air(start_c, 1.0),
        weather=tuple(weathers),
        temperature=(temperature,) * decisions,
        humidity=(humidity,) * decisions,
        lines=lines,
    )


def _closed_loop(solved: tuple[Lines, ...], given: Solve) -> tuple[list[float], list[float]]:
    """The toy house's air after each rule decision, and the heater's level
    at each, under the lines solved."""
    air, temperatures, heater = given.air, [], []
    for lines, weather in zip(solved, given.weather, strict=True):
        for _ in range(15):
            humid = relative_humidity_pct(air.temperature_c, air.humidity_g_kg)
            heat = RULES.heater_level(air.temperature_c, lines)
            vent = RULES.vent_level(air.temperature_c, humid, lines)
            heater.append(heat)
            air = TOY.step(air, heat, vent, weather, duration_s=60.0)
            temperatures.append(air.temperature_c)
    return temperatures, heater


def test_its_optimiser_holds_a_cold_night_at_its_bands_foot() -> None:
    """Case A: 5 °C outside, still and dark; the band's foot 16 °C at 0.03
    EUR m⁻² a kelvin-hour, the heat 0.02508 EUR MJ⁻¹, so holding the band
    costs less than leaving it (1500 W/K is 0.054 MJ m⁻² a kelvin-hour,
    0.00135 EUR). From 16 °C, every heating line is the one that holds the
    air at 16 °C: h* = 0.55, so 19.130725 °C. A′: at a penalty under the
    heat's, 0.001 EUR, the heater is left off."""
    problem = _problem(NO_MOVES)
    dark = Weather(5.0, 1.0, 0.0, 0.0)
    level, line = _heating_line(5.0, 16.0)
    given = _given([dark] * 24, Bound(16.0, 1e3, 0.03), UNBOUNDED, Lines(25.0, 30.0, 90.0), 16.0)
    solved = problem.solve(given)
    assert solved is not None
    assert max(abs(lines.heating_c - line) for lines in solved.lines) <= LINE_TOLERANCE_K
    cost = 0.02508 * 30000.0 * level * 6 * 3600 / 1e6 / 100.0
    assert problem.cost == pytest.approx(cost, rel=COST_TOLERANCE)

    cheap = _given([dark] * 24, Bound(16.0, 1e3, 0.001), UNBOUNDED, Lines(25.0, 30.0, 90.0), 16.0)
    solved = problem.solve(cheap)
    assert solved is not None
    _, heater = _closed_loop(solved.lines, cheap)
    assert max(heater) <= OFF_TOLERANCE


def test_its_optimiser_follows_the_weather_to_come() -> None:
    """Case C: as A, the outside falling from 5 °C to 3 °C at the horizon's
    middle: the lines before it hold 16 °C at 5 °C outside, 19.130725 °C,
    and those after it at 3 °C, h* = 0.65, so 19.403278 °C."""
    problem = _problem(NO_MOVES)
    weathers = [Weather(5.0, 1.0, 0.0, 0.0)] * 12 + [Weather(3.0, 1.0, 0.0, 0.0)] * 12
    given = _given(weathers, Bound(16.0, 1e3, 0.03), UNBOUNDED, Lines(25.0, 30.0, 90.0), 16.0)
    solved = problem.solve(given)
    assert solved is not None
    for step, lines in enumerate(solved.lines):
        _, line = _heating_line(5.0 if step < 12 else 3.0, 16.0)
        assert abs(lines.heating_c - line) <= LINE_TOLERANCE_K, step


def test_its_optimiser_vents_a_sunny_day_down_to_its_bands_top() -> None:
    """Case B: 20 °C outside, a 4 m/s wind and 400 W/m² of sun, 20 kW on the
    toy's floor, which would hold its shut air at 33.3 °C; the band's top
    26 °C. The vents must exchange 20 kW / (1200 J/m³K × 6 K) − 1.25 m³/s =
    1.527778 m³/s, 2 m³/s per m² of aperture, so open to the level whose
    aperture is 0.763889 m², found by bisection; the ventilation line that
    gives that level at 26 °C is the first line. Venting costs nothing, so
    the lines after it are not one; from a ventilation line of 30 °C, the
    paper's penalty on moves makes the first the line that just holds the
    band, its penalty's slope there above the move's. The heater is left
    off."""
    problem = _problem()
    sunny = Weather(20.0, 1.0, 4.0, 400.0)
    needed = 20000.0 / (HEAT_CAPACITY * 6.0) - CONDUCTANCE_W_K / HEAT_CAPACITY
    low, high = 0.0, 1.0
    for _ in range(100):
        middle = (low + high) / 2
        low, high = (middle, high) if TOY.aperture_m2(middle) * 2.0 < needed else (low, middle)
    level = (low + high) / 2
    band = RULES.venting_band_k
    line = 26.0 - band / 2 - band / (2 * math.log(100)) * math.log(level / (1 - level))
    given = _given([sunny] * 24, Bound(-1e3, 26.0, 0.03), UNBOUNDED, Lines(0.0, 30.0, 90.0), 26.0)
    solved = problem.solve(given)
    assert solved is not None
    assert abs(solved.lines[0].venting_c - line) <= LINE_TOLERANCE_K
    temperatures, heater = _closed_loop(solved.lines, given)
    assert max(heater) <= OFF_TOLERANCE
    assert max(temperatures) <= 26.0 + AIR_TOLERANCE_K


def test_its_solver_runs_on_one_thread() -> None:
    """Once a problem is built, IPOPT's linear algebra runs on one thread,
    where CasADi ships an OpenBLAS of its own, which by default would take a
    thread for each core: so that a solve gives the same numbers in every
    process, however loaded the machine (see the problem's module)."""
    _problem()
    import casadi

    openblas = casadi_openblas(Path(casadi.__file__).parent)
    if openblas is None:
        pytest.skip("CasADi runs on no OpenBLAS of its own here")
    assert openblas.openblas_get_num_threads() == 1


# A short run as the first benchmark's oracle reference: its house for three
# hours from midnight, its first hour the warm-up, on its first tuning
# condition.
SHORT_END_S: Final = 3 * 3600.0


def test_it_runs_as_the_benchmarks_oracle_reference_within_its_budget(tmp_path: Path) -> None:
    """Made from its entry, its house model a file of its own the record
    digests, it runs every minute as the benchmark's oracle reference: no
    decision over the benchmark's compute budget, every action carried out,
    every 15 minutes a solve that succeeds; it is scored on the benchmark;
    and its record replays to its digest."""
    pytest.importorskip("casadi")
    from greenhouse_sim.experiment.paired import EPISODES, SCORES, check_record, run_experiment
    from greenhouse_sim.services.simulator import Simulator

    short = FIRST.model_copy(
        update={
            "name": "climate-spring-short",
            "episodes": FIRST.episodes.model_copy(
                update={"end_s": SHORT_END_S, "warm_up_s": 3600.0}
            ),
        }
    )
    oracle = short.reference("economic-nmpc")
    assert oracle is not None and oracle.budget is not None
    experiment = {
        "experiment_id": "economic_nmpc",
        "scenario_id": short.scenario.scenario_id,
        "principal": short.principal.model_dump(mode="json"),
        "end_s": SHORT_END_S,
        "conditions": [short.conditions.tuning[0].model_dump(mode="json")],
        "policies": [
            {
                "factory": "greenhouse_sim.baselines.economic_nmpc:EconomicNmpc",
                "settings": {"house_model": str(HOUSE_MODEL)},
                "files": ["house_model"],
            }
        ],
        "compute_budget_s": short.episodes.compute_budget_s,
        "budget": oracle.budget.model_dump(mode="json"),
        "benchmark": short.named.model_dump(mode="json"),
        "reference": "economic-nmpc",
    }
    authorisation = AuthorisationConfig(
        version=1,
        groups=(
            AuthorisationGroup(
                group_id="policies", principals=frozenset({short.principal}), grants=short.grants
            ),
        ),
    )
    out = tmp_path / "results"
    with Simulator(authorisation=authorisation) as simulator:
        (record,) = run_experiment(
            simulator,
            json.dumps(experiment).encode(),
            out,
            said=lambda _: None,
            benchmarks=(short,),
        )
        assert record.policy.identity.name == "economic_nmpc"
        digest = hashlib.sha256(HOUSE_MODEL.read_bytes()).hexdigest()
        made = record.policy.made
        assert made is not None and [f.sha256 for f in made.files] == [digest]
        assert len(record.trace) == SHORT_END_S / 60 + 1
        assert not any(decision.skipped for decision in record.trace)
        assert max(d.took_s for d in record.trace) < short.episodes.compute_budget_s
        assert record.outcomes and all(o.status == OutcomeStatus.EXECUTED for o in record.outcomes)
        scores = EpisodeScores.model_validate_json((out / SCORES / "0.json").read_text())
        assert scores.benchmark == short.named
        priced = next(m for m in scores.measures if m.name == "priced-score")
        assert isinstance(priced.value, float)
        written = EpisodeRecord.model_validate_json((out / EPISODES / "0.json").read_text())
        assert check_record(simulator, written).same


class _Believing(EconomicNmpc):
    """The controller, keeping the levels it takes for those in force after
    each decision."""

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        super().start(context, budget)
        self.first = dict(self._sent)
        self.believed: list[tuple[datetime, dict[str, float]]] = []

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        decision = super().decide(at, delivered)
        self.believed.append((at, dict(self._sent)))
        return decision


# A decision's time, when the runner is made to skip it: past any budget.
LATE_S: Final = 1e6
SKIPPING_END_S: Final = 1800.0


def _every_third_late() -> Callable[[], float]:
    calls = itertools.count(1)

    def timer() -> float:
        # Called twice a decision, as it starts and as it ends: the end of
        # decisions 1, 4, 7 and so on is late.
        call = next(calls)
        decision, end = divmod(call - 1, 2)
        return call * 1e-3 + (LATE_S if end and decision % 3 == 1 else 0.0)

    return timer


@pytest.mark.slow
def test_a_level_given_at_a_skipped_decision_is_given_again() -> None:
    """Half an hour of the benchmark's greenhouse, every third decision skipped
    by the runner as past its budget: after each decision acted on, the
    levels the controller takes for those in force are those carried out,
    a level a skipped decision gave given again."""
    pytest.importorskip("casadi")
    from greenhouse_sim.experiment import Episode, carry_out_episode
    from greenhouse_sim.services.simulator import Simulator

    oracle = FIRST.reference("economic-nmpc")
    assert oracle is not None and oracle.budget is not None
    policy = _Believing({"house_model": str(HOUSE_MODEL)}, None)
    episode = Episode(
        scenario_id=FIRST.scenario.scenario_id,
        policy=policy,
        principal=FIRST.principal,
        end_s=SKIPPING_END_S,
        condition=FIRST.conditions.tuning[0],
        compute_budget_s=FIRST.episodes.compute_budget_s,
        budget=oracle.budget,
        goals=FIRST.context_goals(),
        cadence=FIRST.episodes.cadence,
        observations_every_s=FIRST.episodes.observations_every_s,
    )
    authorisation = AuthorisationConfig(
        version=1,
        groups=(
            AuthorisationGroup(
                group_id="policies", principals=frozenset({FIRST.principal}), grants=FIRST.grants
            ),
        ),
    )
    with Simulator(authorisation=authorisation) as simulator:
        record = carry_out_episode(simulator, episode, timer=_every_third_late()).record

    skipped = {decision.at for decision in record.trace if decision.skipped}
    assert any(isinstance(d.decision, Revise) for d in record.trace if d.at in skipped)
    ran = [
        (outcome.started_at, outcome.action)
        for outcome in record.outcomes
        if outcome.status in RAN and isinstance(outcome.action, SetLevel)
    ]
    ends = [at for at, _ in policy.believed[1:]] + [None]
    for (at, believed), until in zip(policy.believed, ends, strict=True):
        if at in skipped:
            continue
        for device, level in believed.items():
            carried = [
                action.level
                for started, action in ran
                if action.device_id == device
                and started is not None
                and (until is None or started < until)
            ]
            assert (carried[-1] if carried else policy.first[device]) == level, (at, device)


def test_its_settings_are_its_provenances_parameters() -> None:
    """Each parameter its provenance lists is its settings' default, or its
    house model's step and horizon."""
    settings = EconomicNmpcSettings(house_model=str(HOUSE_MODEL))
    rules = settings.rules
    by_name = {p.name: p.value for p in provenance("economic_nmpc").parameters}
    expected = {
        "heating_band_k": rules.heating_band_k,
        "venting_band_k": rules.venting_band_k,
        "humidity_band_pct": rules.humidity_band_pct,
        "venting_most": rules.venting_most,
        "heating_c_low": settings.heating_c[0],
        "heating_c_high": settings.heating_c[1],
        "venting_c_low": settings.venting_c[0],
        "venting_c_high": settings.venting_c[1],
        "humidity_pct_low": settings.humidity_pct[0],
        "humidity_pct_high": settings.humidity_pct[1],
        "dead_band_most_k": settings.dead_band_most_k,
        "paper_heat_weight": settings.paper_heat_weight,
        "paper_move_weight_venting": settings.paper_move_weights[0],
        "paper_move_weight_heating": settings.paper_move_weights[1],
        "paper_move_weight_humidity": settings.paper_move_weights[2],
        "line_step_s": settings.line_step_s,
        "horizon_steps": settings.horizon_steps,
        "decide_every_s": settings.decide_every_s,
        "heat_eur_mj": settings.heat_eur_mj,
        "first_heating_c": settings.first_lines[0],
        "first_venting_c": settings.first_lines[1],
        "first_humidity_pct": settings.first_lines[2],
        "line_digits": settings.line_digits,
        "level_step": settings.level_step,
        "most_iterations": settings.most_iterations,
    } | {
        f"penalty_{goal.replace('-', '_')}": price
        for goal, price in settings.penalties_eur_m2.items()
    }
    assert by_name == expected


def test_a_lines_move_costs_the_heat_the_papers_weights_give() -> None:
    """The paper's weights: a move of the heating line by 1 K a step weighs
    as 1e-6 / 5715e-9 W m⁻² of heat for the step, 0.17498 W m⁻² for 900 s,
    1.5748e-4 MJ m⁻², at 0.02508 EUR MJ⁻¹; the ventilation line's ten times
    that, the humidity line's the heating line's."""
    heating, venting, humidity = EconomicNmpcSettings(house_model="m.json").move_eur_m2()
    assert heating == pytest.approx(0.02508 * 1e-6 / 5715e-9 * 900 / 1e6, rel=1e-12)
    assert venting == pytest.approx(10 * heating, rel=1e-12)
    assert humidity == pytest.approx(heating, rel=1e-12)


def test_its_lines_and_levels_are_rounded() -> None:
    lines = Lines(19.1307253, 24.0004999, 85.12345).rounded(3)
    assert (lines.heating_c, lines.venting_c, lines.humidity_pct) == (19.131, 24.0, 85.123)
