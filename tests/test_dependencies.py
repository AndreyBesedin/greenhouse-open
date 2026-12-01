"""Each open package imports only what it declares.

A package here may import the standard library, itself, and the
distributions listed in its own `pyproject.toml` - nothing else. That one
rule keeps the open core publishable: an import of a package that is not a
declared dependency, including anything that only exists in some
application consuming these packages, fails here before it fails for a user who
installed the package on its own. An optional extra's distribution is
imported only within the code that needs it, never as a module is, so that
the package imports without it.
"""

import ast
import pathlib
import re
import sys
import tomllib
from typing import Final

import pytest

OPEN = pathlib.Path(__file__).resolve().parents[1]
PACKAGES = ("greenhouse_protocol", "greenhouse_sim", "greenhouse_adapters")

# Distributions whose import name differs from their normalised name.
IMPORT_NAMES: dict[str, str] = {}


def _declared(package: str, *, optional: bool = False) -> set[str]:
    """The import names of a package's dependencies, or of its optional
    extras' if `optional`."""
    project = tomllib.loads((OPEN / package / "pyproject.toml").read_text())["project"]
    requirements = (
        [r for extra in project.get("optional-dependencies", {}).values() for r in extra]
        if optional
        else project.get("dependencies", [])
    )
    names = set()
    for requirement in requirements:
        distribution = re.match(r"[A-Za-z0-9_.-]+", requirement)
        assert distribution, requirement
        normalised = distribution.group(0).lower().replace("-", "_")
        names.add(IMPORT_NAMES.get(normalised, normalised))
    return names


def _imports(package: str) -> set[tuple[str, int, str]]:
    found = set()
    for path in (OPEN / package / package).rglob("*.py"):
        tree = ast.parse(path.read_text(), str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                modules = [node.module]
            elif isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            else:
                continue
            for module in modules:
                found.add(
                    (
                        path.relative_to(OPEN).as_posix(),
                        node.lineno,
                        module.split(".")[0],
                    )
                )
    return found


@pytest.mark.parametrize("package", PACKAGES)
def test_a_package_imports_only_the_standard_library_itself_and_its_dependencies(
    package: str,
) -> None:
    allowed = {
        package,
        *_declared(package),
        *_declared(package, optional=True),
        *sys.stdlib_module_names,
    }
    undeclared = sorted(item for item in _imports(package) if item[2] not in allowed)
    assert not undeclared, f"{package} imports undeclared packages:\n" + "\n".join(
        f"  {path}:{lineno} imports {name}" for path, lineno, name in undeclared
    )


@pytest.mark.parametrize("package", PACKAGES)
def test_an_optional_extra_is_imported_only_where_it_is_needed(package: str) -> None:
    """An optional extra's distribution is imported within a function, not
    as a module is, so that the package imports without the extra."""
    optional = _declared(package, optional=True)
    at_import = sorted(
        (path.relative_to(OPEN).as_posix(), node.lineno, alias)
        for path in (OPEN / package / package).rglob("*.py")
        for node in _run_at_import(ast.parse(path.read_text(), str(path)).body)
        for alias in _imported(node)
        if alias in optional
    )
    assert not at_import, at_import


def _run_at_import(statements: list[ast.stmt]) -> list[ast.stmt]:
    """The statements a module runs as it is imported: its own, and those
    of its conditions and handlers, but not its functions' or classes'."""
    found: list[ast.stmt] = []
    for statement in statements:
        found.append(statement)
        if isinstance(statement, ast.If):
            found += _run_at_import(statement.body) + _run_at_import(statement.orelse)
        elif isinstance(statement, ast.Try):
            found += _run_at_import(statement.body) + _run_at_import(statement.orelse)
            found += _run_at_import(statement.finalbody)
            for handler in statement.handlers:
                found += _run_at_import(handler.body)
    return found


def _imported(statement: ast.stmt) -> list[str]:
    """The top-level names an import statement imports."""
    if isinstance(statement, ast.ImportFrom) and statement.level == 0 and statement.module:
        return [statement.module.split(".")[0]]
    if isinstance(statement, ast.Import):
        return [alias.name.split(".")[0] for alias in statement.names]
    return []


def test_the_protocol_depends_on_no_other_open_package() -> None:
    """The protocol is what every other package builds on, so it builds on
    none of them."""
    assert not _declared("greenhouse_protocol") & set(PACKAGES)


def test_ground_truth_is_read_only_by_the_simulators_evaluation() -> None:
    """Ground truth leaves the simulator only through its evaluation
    interface, never into what a sensor would see."""
    readers = sorted(
        path
        for path, _, _ in _imports_with_modules("greenhouse_sim")
        if not path.startswith("greenhouse_sim/greenhouse_sim/evaluation/")
    )
    assert not readers, readers


# What a policy's port is made of in the simulator's process (decision
# 0061), with its capability context, the consumer interface's batches it
# reads by, and the port served over the network; and what of the simulated
# world it imports nothing of: the ground truth and the evaluation that
# reads it, the evaluator's instruments and scoring among it (decision
# 0082), the experiment's runner that hands the evaluator each episode's
# run, the air's fields and flows, the crop's state, the weather's series,
# the scene, the timeline, and the local API.
POLICY_PORT_MODULES: Final = (
    "greenhouse_sim/greenhouse_sim/services/policy_port.py",
    "greenhouse_sim/greenhouse_sim/services/forecasts.py",
    "greenhouse_sim/greenhouse_sim/services/policy_context.py",
    "greenhouse_sim/greenhouse_sim/services/consumer.py",
    "greenhouse_sim/greenhouse_sim/services/policy_requests.py",
)
NOT_A_POLICYS: Final = (
    "greenhouse_sim.ground_truth",
    "greenhouse_sim.evaluation",
    "greenhouse_sim.experiment.paired",
    "greenhouse_sim.fields",
    "greenhouse_sim.airflow",
    "greenhouse_sim.cfd",
    "greenhouse_sim.services.fields",
    "greenhouse_sim.services.grid",
    "greenhouse_sim.biology",
    "greenhouse_sim.core.crop",
    "greenhouse_sim.services.crop",
    "greenhouse_sim.services.plants",
    "greenhouse_sim.weather",
    "greenhouse_sim.scene",
    "greenhouse_sim.services.timeline",
    "greenhouse_sim.api",
)


# The baselines a benchmark compares policies with (decision 0081): policies
# like any other, held to what the port's modules may import.
BASELINES: Final = "greenhouse_sim/greenhouse_sim/baselines"


def _a_policys_modules() -> list[str]:
    """The port's modules, and every baseline's."""
    baselines = sorted(p.relative_to(OPEN).as_posix() for p in (OPEN / BASELINES).glob("*.py"))
    assert baselines, f"no module in {BASELINES}"
    return [*POLICY_PORT_MODULES, *baselines]


def test_a_policys_port_imports_nothing_a_policy_may_not_read() -> None:
    """Its modules, and the baselines', reach the run through the playback
    and the context's sources, not the simulated world's state. This holds
    what they import themselves; it is not a sandbox."""
    imported = sorted(
        (path, lineno, module)
        for path in _a_policys_modules()
        for lineno, module in _modules_imported(OPEN / path)
        if _not_a_policys(module)
    )
    assert not imported, imported


# What the runner hands the evaluator alone once a policy has stopped: the
# run as carried out, which the playback gives (decision 0082).
RUN_CARRIED_OUT: Final = "run_carried_out"


def test_a_policys_port_reads_nothing_of_what_its_evaluator_reads() -> None:
    """The evaluator's instruments are a module the port's may not import,
    and none of them, nor a baseline, asks the playback for the run as
    carried out."""
    asked = sorted(
        (path, node.lineno)
        for path in _a_policys_modules()
        for node in ast.walk(ast.parse((OPEN / path).read_text(), path))
        if isinstance(node, ast.Attribute) and node.attr == RUN_CARRIED_OUT
    )
    assert _not_a_policys("greenhouse_sim.evaluation.instruments")
    assert _not_a_policys("greenhouse_sim.evaluation.instruments.Instruments")
    assert _not_a_policys("greenhouse_sim.evaluation.scoring.score_episode")
    assert _not_a_policys("greenhouse_sim.experiment.paired.score_record")
    assert not _not_a_policys("greenhouse_sim.evaluations")
    assert not asked, asked


def _not_a_policys(module: str) -> bool:
    return any(module == banned or module.startswith(f"{banned}.") for banned in NOT_A_POLICYS)


def _modules_imported(path: pathlib.Path) -> list[tuple[int, str]]:
    """Each module a file imports, by its full name, with its line."""
    found = []
    for node in ast.walk(ast.parse(path.read_text(), str(path))):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found += [(node.lineno, node.module)]
            found += [(node.lineno, f"{node.module}.{alias.name}") for alias in node.names]
        elif isinstance(node, ast.Import):
            found += [(node.lineno, alias.name) for alias in node.names]
    return found


def _imports_with_modules(package: str) -> set[tuple[str, int, str]]:
    """Like `_imports`, but only imports of the ground-truth module."""
    found = set()
    for path in (OPEN / package / package).rglob("*.py"):
        tree = ast.parse(path.read_text(), str(path))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.ImportFrom)
                and node.module
                and node.module.startswith("greenhouse_sim.ground_truth")
            ):
                found.add((path.relative_to(OPEN).as_posix(), node.lineno, node.module))
    return found
