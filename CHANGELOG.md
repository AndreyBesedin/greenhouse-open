# Changelog

All three packages share a version while the protocol settles. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
project uses [semantic versioning](https://semver.org/): a change that
breaks the conformance checks is a major version.

Each version's entries are written at its release, from the descriptions of
the pull requests merged since the one before, each giving its own under
`## Changelog` (decision 0056); no pull request edits this file. The
Unreleased section holds the entries written here before that.
`uv run release changes` prints what the next release would say.

## Unreleased

## 0.9.0 - 2026-12-02

The first benchmark, `climate-spring` version 1, is packaged with its
baselines, its references and its report (P25.4 to P25.10, decisions 0081
and 0082). An experiment names the benchmark it runs on, and the runner
refuses it where it departs from it. Five matched baselines carry their
provenance: nothing on, a naive heater, a thermostat with vents, the
conventional controller after GreenLight's lines, and a grower's practice,
AGC4's setpoints, as a proxy. Beside them are the house's own controller as
the privileged reference, and the economic controller of Panagopoulos et al.
(2025), given the weather to come, as the oracle reference, its solver in
the optional extra `nmpc`. The report gives paired differences with their
intervals, feasibility, heat against time outside the band, and the priced
ranking; the benchmark's first result, on its held-out conditions, is in
`research/benchmarks/climate_spring_v1/` (P25.11). An experiment's episodes
run in parallel, and far faster when a policy revises its plan often. A
house's described cover gives the house's air its glass's U and the sunlight
what it passes, and a third model of the house's air, `vanthoor`, reads it
(P24.2, P24.3). A crop grown by area is charted day by day, not drawn
(P26.1, decision 0083). What breaks: the capability context is at version 2,
which a reader of version 1 refuses; the scene's schema is 18, which a
viewer built for 17 refuses; a checkpoint of the TOMGRO or Vanthoor house
downloaded before is refused on upload; and a scenario that gives the house
air's glazing U beside a described cover is refused. Run ids, replay digests
and other checkpoints do not change, and an episode's record written by
0.8.0 replays to its digest.

- `greenhouse-sim`: a house's described cover gives `grid` and `whole_house` their glass's U, wall by wall and over the roof, and the sunlight what it passes of the sun and the sky. A scenario that gives the house air's `glazing_u_w_m2k` beside a cover is refused, naming both (decision 0080). (#762)
- `greenhouse-sim`: under a described cover, the sunlight's diffuse sky passes each wall's and the roof's own sheet, for the share of the sky the floor sees through each. Before, it passed the roof's sheet alone. (#768)
- viewer: the setup builder says under each greyed button why it cannot be used, each of the draft's errors in full and an identifier a kept draft has. It says under the button pressed why the simulator refused a save, run, start, draft, copy, open or import. The first form and the copy of a scenario's house refuse a kept draft's identifier at its field, before drafting. The first form says at each field what the simulator refused of it. (#769)
- `greenhouse-sim`: the whole house no longer works out the grid's air flow it does not use. A long run with a heater that changes level often runs several times faster and in a fraction of the memory: an 11-day comparison window went from 362 s and 11.9 GB to 73 s and 0.38 GB. Its air is the same to the last digit. (#770)
- `greenhouse-sim`: a third model of the house's air, `vanthoor`, chosen in a manifest's `models.house_air`. The house's air is one volume beside its cover's two layers for each glass and the sky, after Vanthoor (2011) as GreenLight 2.0.7 writes it. It reads the described cover's sheets, or single glass, and refuses a configured glazing U beside it. Its checkpoints keep the cover's layers as the house air's model state. Runs of `grid` and `whole_house` scenarios, their ids, checkpoints and digests do not move. (#772)
- `greenhouse-sim`: a crop grown by area (Reduced-State TOMGRO, Vanthoor's model) is charted, not drawn (decision 0083).
  - `GET /api/scenarios/{id}/area_crop` answers its course up to a moment (`area_crop.schema.json`): each row's states at each day's start, in the model's own units per m² of its basis, with its area; the house's value, the rows' mean weighted by their areas; and the model by its name in words (`model_name`). A crop grown plant by plant is not found there.
  - A day already worked out is answered without living the crop again, and a new day lives that day's steps alone.
  - The scenario list says how each scenario's crop is grown (`crop_grown_by`: `plants` or `area`).
  - The scene no longer draws a canopy. Its schema is 18, without the `CANOPY` kind, and the scene of a crop grown by area has no crop entities. A viewer built for schema 17 refuses it.
  - The TOMGRO and Vanthoor houses' versions (manifest digests) moved with their notes, so a checkpoint of either downloaded before is refused on upload. Run ids and replay digests do not change. (#773)
- viewer: "Crop by area" charts a crop grown by area among the House panels of a climate run's view. Each quantity its model gives is charted as the house's line through the run's days up to the moment drawn, over its rows' least to most, with its values then in words, labelled as the model's predictions. When a later day cannot be read, its earlier charts stay and the panel says so. The canopy box over each row is gone. (#773)
- `greenhouse-protocol`: a benchmark is a file, `greenhouse_protocol.benchmark.Benchmark`, published as `benchmark.schema.json`, with its digest and its refusals; and a goal may name the hours of the day it holds in (`DailyHours`), `measuring.within_hours` narrowing a measure's window to them. The capability context moves to version 2: a reader of version 1 refuses it. (#777)
- `greenhouse-sim`: the first climate benchmark, `climate-spring` version 1, is packaged (`greenhouse_sim.benchmarks`) with its scenarios `benchmark_greenhouse` and `benchmark_greenhouse_loops`. An experiment may name a benchmark and a reference of it (`benchmark`, `reference`): the runner then refuses it where it departs from the benchmark, gives each policy's context the benchmark's goals, holds its cadence to the benchmark's bounds, and scores its episodes on the benchmark. `greenhouse-protocol`: a benchmark's episodes state how often a policy is given its sensors' readings (`BenchmarkEpisodes.observations_every_s`); an episode's record names the goals its policy's context gave it and that cadence (`EpisodePolicy.goals`, empty, and `observations_every_s`, 300 s, off a benchmark). (#778)
- `greenhouse-sim`: `greenhouse_sim.baselines`, three simple-rule policies for benchmarks: `nothing_on`, `naive_heating` (example 03's rule, which the example now imports from there) and `thermostat_and_vents`, each with a provenance file. `greenhouse-protocol`: `greenhouse_protocol.baseline.BaselineProvenance`, a baseline's provenance, published as `baseline-provenance.schema.json`. (#779)
- `greenhouse-sim`: `greenhouse_sim.baselines.controller_loops`, the first benchmark's privileged reference: a policy that keeps everything, so that the house's own controller runs its reference scenario. (#780)
- `greenhouse-sim`: a benchmark's report, `python -m greenhouse_sim.evaluation report`, from the directories of experiments run on it. It gives paired differences against a comparator with bootstrap intervals over conditions, feasibility by the benchmark's tolerances, the heat against time outside the band with its front, the priced ranking at half, stated and double penalties, the harvest as a prediction, and references apart, as JSON and Markdown. The runner's directory names move to `greenhouse_sim.evaluation.experiment_directory`; `greenhouse_sim.experiment.paired` still gives them. (#781)
- `greenhouse-sim`: an experiment's episodes run in parallel with `run_experiment(..., jobs=N)` or `python -m greenhouse_sim.experiment run --jobs N`, each in a process of its own; the records and scores are those of one job but for the decisions' times. (#782)
- `greenhouse-sim`: an experiment's episodes run far faster when their policy revises its plan often: a stepped playback works its day out only as far as the clock needs, keeping what a revision does not change. Records are unchanged. (#787)
- `greenhouse-sim`: a privileged forecaster of the weather to come (`greenhouse_sim.experiment.oracles.WeatherTruth`, provider `weather-truth`) for oracle references. An episode's forecasters are built from its information budget's providers when none are given; matched budgets are served as before. (#783)
- `greenhouse-sim`: `greenhouse_sim.baselines.katzin_2021_controls`, the conventional controller after GreenLight's heating and ventilation lines for Katzin (2021), its reference values under `research/baselines/katzin_2021_controls/`. (#784)
- `greenhouse-sim`: `greenhouse_sim.baselines.agc4_reference_setpoints`, a grower's practice as a proxy: AGC4's Reference compartment's setpoints by hour of the day (20 to 26 October 2024, CC BY 4.0, attributed in `NOTICE`), driving the conventional controller's rules. (#785)
- `greenhouse-sim`: `greenhouse_sim.baselines.economic_nmpc`, the published economic controller of Panagopoulos et al. (2025) as the first benchmark's oracle reference, with its fitted house model. CasADi is an optional extra, `nmpc`. (#786)

## 0.8.0 - 2026-11-20

A run is watched, steered and started from its replay (P22): one *Play*, a
change made while its worker computes it steering that run from the moment
reached, and a new run's form. The simulator no longer plays a run back in
its own process (decision 0074): the local API's playback routes, the
consumer interface's and the gateway's routes, the server's `--play` options
and the simulator's book of playbacks are gone, each entry below saying what
to use instead; a stored run's answer loses `paused`, and `Playback` its
restart. An experiment pairs policies on a run's conditions, each episode
with its record and digest, run and checked from `python -m
greenhouse_sim.experiment` (P23, decision 0075), and scored as each policy
stops on the protocol's first benchmark measures (P25.1 to P25.3, decisions
0081 and 0082). A crop parameter set is a file, named, versioned and told
apart by its digest, kept and served by the simulator, edited in the builder
and chosen for a run (P20, decision 0077). A house may describe its
components, and a recorded weather the sky's longwave and the measured
diffuse light, which no model reads yet (P24.2). Run ids, checkpoints and
replay digests do not change; 0.7.0 cannot carry on or fork an epoch whose
log holds an authorisation entry.

- viewer: the builder's placeholder text, in the inspector's field to set, now reads clearly in the dark theme (5.2:1, where it was 2.4:1). (#623)
- greenhouse-sim: an epoch keeps its authorisation. The rights it begins under, unless they are the local operator's, and each change made while it runs are entries of its log (`"kind": "authorisation"`), applied again at their moments. A run computed by a worker is now decided under the server's `--authorisation` and its changes (`Simulator.authorise`) instead of the local operator's rights. An epoch whose rights were withdrawn while it ran can be carried on to its end, and a fork goes on under the rights in force at its instant, or the forking server's if they differ. An epoch kept before this is carried on under the local operator's rights, as its worker had them. Run ids, the manifest, commit and checkpoint formats, and the digests of epochs under the local operator's rights do not change. 0.7.0 cannot read a log with the new kind, so it can neither carry on nor fork an epoch that has one. (#624)
- greenhouse-sim: `GET /api/room` answers the room a simulator has for runs: the workers busy, the runs waiting and the disk free, each beside its limit, and the refusal a run asked for now would be given (`room.schema.json`). A stored run's answer also carries `wall_s`, its workers' time from each start, and `past_limit`, whether a limit ended it. (#626)
- viewer: the runs dialog and the start page's recent runs say what each run used (bytes kept, days computed, CPU, peak memory, wall time, "not measured" where no worker measured it) and why a failed one failed. A run a limit ended can be resumed from its row. The start page shows the workers busy, the runs waiting and the disk free against the limits. A start or resume refused for a limit says so in the simulator's words where it was asked. Sizes are written in decimal units, as the simulator's own messages give them. (#626)
- greenhouse-sim: a worker whose own time or memory limit ends its epoch as it starts is no longer told that another process has the epoch; the epoch is ended past its limit, with its usage kept, as it should be. (#629)
- viewer: A heating target or a level set in a replay's panels while its run is being computed now steers that run from the moment its worker has reached, instead of forking it. The replay says when the run took the change, or why it was refused. Once a run has ended, a change in its replay forks it, as before. (#631)
- viewer: a run is watched in one way, its replay. *Follow* is gone from the start page's list of runs and from a scenario's dialog, and *Replay* of a run still being computed now opens at its newest day and follows it. (#637)
- viewer: the setup builder's buttons are drawn like the rest of the viewer's,
  and each is at least 24 px each way. (#638)
- viewer: the setup builder's fields are drawn like the rest of the viewer's,
  each control at least 24 px tall, and a refused identifier says why in the
  warning colour. (#639)
- viewer: the setup builder's item, palette and inspector fields are drawn
  like the rest of the viewer's, each control at least 24 px tall. (#640)
- viewer: the setup builder names the house's origin and its first row's
  apart, lays its run step out so a date shows whole, and names its weathers
  in words. (#641)
- viewer: a replay played at speed keeps its panels on the timeline's day. It asks the simulator for the climate field of the moment the timeline will reach and draws it when the timeline gets there, with each day's first minute ready as the day begins. At 10 s a day the panels read the timeline's day 96 to 97% of the time, against 54 to 59% before. (#643)
- greenhouse-sim: a run can be started under another weather and for fewer days than
  its scenario's: `POST /api/scenarios/{id}/runs?weather=cold_spring_day&duration_days=10`.
  The weather is one the scenario lists, and makes another run, as a seed does. Fewer
  days are the same run ended sooner, its first days those of the whole run. A longer
  run is a scenario of its own, made in the builder. A run listed and a replay's
  position say their `weather`, and the replay draws its scene under it. Nothing
  breaks: no run under its own weather changes its id, and what 0.7.0 wrote is read as
  before. One id moves: a run that the viewer's views ask for under another weather, of
  a scenario whose layout places no equipment, is now another run, as one at another
  seed is, since its crop grows under that weather. Its records name it by the new id
  (decision 0075, proposed). (#644)
- viewer: a replay's timeline draws its run's plan lane: each action its plans had due by the moment shown, and what became of it (carried out, late, missed, cancelled or refused, and why), read from the stored run. Actions still to come are not listed in a replay. (#647)
- **Added**, `greenhouse-sim`: a scenario's rows may grow Vanthoor's tomato yield model as Katzin simplified it (`crop_model: "vanthoor_katzin"`, version 1; its section `VanthoorKatzinCrop`: the `greenlight_2_0_7` parameter set, the `house_hours` driver profile version 1, and the canopy's height). It grows by area on each row at an hour's step, its quantities carbohydrate equivalents per m² of floor. Its state is kept in a checkpoint, and a run carries on from it. A canopy sample of it reads its leaf area index. It takes no crop actions or crop work. Its outputs are predictions, not validated on measured data. The published schemas gain the model. (#648)
- viewer: in a run's replay, a selected organ's plant can have a leaf removed, a fruit or a truss harvested, or its stem lowered. While the run is being computed, its worker carries the work out as soon as it can. Once the run has ended, the work makes a fork from the moment shown. (#649)
- **Added**, `greenhouse-sim`: a packaged scenario, the Vanthoor house (`vanthoor_house`): the TOMGRO house's house and season, its four rows growing Vanthoor's model as Katzin simplified it by area for 120 days. Its crop's numbers are predictions, not validated on measured data. (#651)
- viewer: a scenario's new-run form asks for the run's days (up to the scenario's own)
  and its weather, in words, each the scenario's own until changed. It says what the
  scenario's crop is, and *Make a new scenario from this one* opens the builder with that
  scenario chosen to copy. *Open in the viewer* is gone from the runs dialog. A run under
  another weather says so in the list. (#646)
- viewer: moving equipment or a sensor while following a run played back no longer starts that playback over in the moved layout, and the followed view no longer offers a plant's work. In a run's replay, moves make a fork and a plant's work is offered, as before. (#654)
- viewer: **Breaking:** the scenario list no longer offers *Follow*, and the addresses that followed a scenario's run played back are read no more. `/?live=<id>` opens the start page, and `&follow=1` on a scenario's address is ignored. A run is watched as it computes in its replay, whose own `&follow=1` stays. (#655)
- viewer: a scenario's runs dialog opens on the form for a new run, with the scenario's runs listed under it; the *New run* button that opened the form is gone. (#653)
- viewer: the replay's pace reads "Shows a day in" and a new run's "Seconds to compute a day", so that each says whether it is how fast the run is shown or how fast it is computed. (#664)
- `greenhouse-sim`, **breaking**: the local API no longer plays a run back in its own process. These are gone:
  - `/api/scenarios/{id}/playback` and its commands, the deprecated `targets` alias among them;
  - the consumer interface's routes, `/consumer/v1`;
  - the gateway's routes, `/actuation/v1`;
  - the server's `--play`, `--hold` and `--play-seconds-per-day`;
  - the published `playback.schema.json`.

  What to use instead:
  - **Start a run:** ask a worker for it (`POST /api/scenarios/{id}/runs`).
  - **Read its records:** by a cursor through its epoch (`GET /api/runs/{run}/epochs/{n}/observations`, `…/events`, `…/outcomes`).
  - **Steer it:** through its changes (`POST /api/runs/{run}/epochs/{n}/changes`).
  - **Reach it from a policy:** through the policy's port, in the process or over its own server.

  The protocol's `consumer` and `gateway` contracts are unchanged. (#666)
- `greenhouse-sim`, **breaking**: the simulator keeps no book of the runs it plays back (decision 0074). These are gone:
  - `Simulator.playbacks` and `Simulator.cursors`;
  - `greenhouse_sim.services.playback`'s `Playbacks`, `start`, `playback`, `state`, `command`, `set_pace`, `set_targets`, `stop_playbacks` and `stop_epoch`;
  - `greenhouse_sim.services.policy_port.policy_port`;
  - `greenhouse_sim.services.consumer`'s reads by a run's identifier: `runs`, `run`, `greenhouse`, `observations`, `events`, `outcomes`;
  - `Playback`'s `rearranged`, `plays`, `failed`, `working`, `finish` and `tell_to_stop`, its `fork` and `first_epoch` arguments, and `stop`'s `wait`.

  What to use instead: make a `Playback` and keep it yourself, as examples 01 and 02 do: `begin` it, `command` it, read its records with `records_after`, `events_after` and `outcomes_after`, and `stop` it when done; open a policy's port on it with `RunPolicyPort`. Stop a stored epoch with `scheduler.cancel` (`POST /api/runs/{run}/epochs/{n}/stop`). A change of the simulator's authorisation reaches the epochs in its store through the store; a `Playback` of your own takes one through `Playback.authorise`. (#667)
- `greenhouse-sim` and viewer, **breaking**: a stored run's answer (`GET /api/runs`, a scenario's runs, an epoch's) and a position's (`GET /api/positions/{id}`) no longer carry `paused`, which no playback could set once the simulator kept none (decision 0074); their published schemas, `stored_run.schema.json` and `position.schema.json`, lose it. A running epoch reads `running`; whether its replay moves is the position's `playing`. The viewer no longer says a run is *Paused* by a playback. (#668)
- `greenhouse-sim`: **breaking.** `Playback` no longer takes `restart`: `PlaybackCommand.RESTART` is gone, and `PlaybackCommand` has `PLAY` and `PAUSE` only. A new epoch of a run is a worker's resume or a fork. `RunExecutor.forget` is gone. `greenhouse-protocol`'s `STARTED_OVER` reason and the gateway's `restart` are unchanged. (#669)
- viewer: the start page's and the runs dialog's buttons, status chips and
  messages are drawn like the rest of the viewer's: slimmer buttons at least
  44 px wide, and problems in the warning colour wherever they are said. (#674)
- viewer: the start page says what it is for, and offers its two ways in,
  opening a scenario or building one, as equal cards one under the other,
  each with an icon; it has fewer words, and each of its buttons says what it
  does when the pointer is on it. (#675)
- viewer: the replay's header shows its run's status in the same chip as the start page's lists of runs, and tells a screen reader when it changes; its *Make the fork* is drawn as the main answer again. (#677)
- viewer: the replay's controls under the view fold to a stripe along their edge, and stay folded for the next visit; the side panels' stripes are as tall as the panel beside them. Each of the replay's buttons says what it does on hover. *Delete*, asked twice as on the start page, replaces *Other runs* in the replay's header, and goes to the start page once the run is deleted. (#678)
- viewer: *Delete* of a run being computed stops it first, then deletes it, on the start page, in the runs dialog and in the replay, and says so before it is confirmed. A run whose worker the simulator cannot signal reads *stopping* until that worker stops, and can be deleted once it reads Interrupted. (#680)
- `greenhouse-adapters`: the AGC4 2024 final harvest's `HARVEST` event takes its red fruit means over every plant weighed or counted for red fruit, those weighed for red fruit alone included, as the paper's Table 1 does: 219 to 283 g per plant, where it gave 208 to 271 g over the plants weighed whole. Two new parameters, `plants_weighed_for_red_fruit` and `plants_counted_for_red_fruit`, give how many plants each mean is over. Its sums and means of all fruit are unchanged. (#682)
- viewer: a first visit opens in the system's light or dark theme, rather than always dark. A theme chosen with *Light panels* is kept and wins, as before. (#689)
- viewer: the info panel's buttons are drawn as the rest of the viewer's are, compact, at least 24 px each way; *Make the fork* in a panel's fork question is drawn as the main answer again; the timeline, checkpoints, schedule and weather fold as the panel's other sections do. (#696)
- viewer: the HUD's, the inspector's, a move's, a camera's and the plant lab's buttons, and *Controls* and *What am I seeing?*, are drawn as the rest of the viewer's are, compact, at least 24 px each way. (#697)
- viewer: the info panel's heading names what it shows, *Simulation of* a scenario, *Plant lab* or *Test scene*, and a replay's header *Run of* its scenario, in place of "greenhouse-sim viewer"; the line at the panel's foot says the simulator's version, and the branch and commit only when built on a branch of its own, the commit on hover. (#699)
- viewer: the display options are a *Display* card beside *House*, its colours and its overlays each folded to a line that says how they stand, and QA mode a switch of its own. (#700)
- viewer: the equipment and the openings are listed by kind, *Fans*, *Roof vents*, each row by what tells it from the others of its kind, and their lines say a kind at once when its pieces stand alike: `Equipment: fans 100%; heater off`. (#701)
- The viewer at `/view` no longer plays a scenario's climate run on its own: choose a moment on its sliders, or start a run and watch it in the replay. (#702)
- viewer: the replay's pace and the start page's and runs dialog's fields are edged in a colour that stands at least 3:1 against the page in both themes (WCAG 2.2's 1.4.11), where the replay's pace stood at under 2:1. (#704)
- viewer: every *Delete* is drawn in red, and the replay's *Play* and *Pause* in green, each in a colour of its own that stands at least 4.5:1 against the page in both themes; *Delete*'s question was orange, a problem's colour. (#707)
- `greenhouse-sim`: `biology.tomato.vanthoor.growth.leaf_pruning` gives Vanthoor's model's leaf pruning rate, the one its rates already used. The model's behaviour is unchanged. (#703)
- viewer: every alert is drawn in its problem colour (`--warn`), as the design system's `Notice` where it is a paragraph, in the panels, the replay, the builder and the QA pages (P19.12). (#705)
- viewer: keyboard focus shows in one ring on every control, fields, links, folds and the panels' stripes included, where only its buttons had it (P19.12). (#706)
- Fixed: on the start page, Tab from the scenario search now goes to the next control instead of leaving focus on nothing for one press. (#709)
- A run started again after its last epoch was deleted gets a new epoch number. It no longer reuses the deleted one's number, so the deleted run's address no longer opens it. (#710)
- A replay of a run shorter than its scenario no longer lists a schedule command after the run's end as the next to come. (#712)
- `greenhouse-sim`: the Reduced-State TOMGRO and Vanthoor crop models' parameters now publish a JSON Schema (`parameters.schema.json` beside each model). Each parameter has its description, its unit, its source and its range, with where each end of the range comes from. A parameter model refuses a value outside a range. TOMGRO's αF, DFmax and TRGH are at most 1 and its m below 1; Vanthoor's θ, ηCO2,AirStom and PAR reflections are at most 1. Physical constants, D, T25K and TRGH are marked read only. No run's identity or result changes. (#720)
- `greenhouse-sim`: a crop parameter set is a file (`biology/parameter_set.schema.json`). It names its model, name, version, base, the values it changes with why, the model version and cultivar it was made for, and is told apart by the SHA-256 of its model and every value it resolves to. `greenhouse_sim.biology.parameter_sets` reads, checks, resolves and compares sets. The published TOMGRO and Vanthoor sets are sets with pinned digests. Vanthoor's parameters refuse a buffer or temperature-inhibition least that is not below its most. No run changes. (#721)
- `greenhouse-sim`: `greenhouse_sim.containers` runs an outside tool in its container, from an image pinned by its digest. It builds the `docker run`: as the host's user on Linux, as the image's user under Docker Desktop. It measures a run's exit status, time and peak memory, and checks that Docker Hub still serves a pinned digest. OpenFOAM's runner uses it, and on macOS and Windows its container now also gets `HOME=/tmp`, as it did on Linux. (#722)
- `greenhouse-sim`: an experiment's episode can run on a condition, `Episode(condition=Condition(seed=…, weather=…, duration_days=…))`, its run's seed, weather and days as a run started from the API takes them (decision 0075). With no condition it runs on the scenario's own run, as before. `PolicyEntry(factory="module:callable", settings={…}, seed=…).make()` makes a fresh policy from its factory, given its settings and seed. No run id, digest or existing interface changes. (#726)
- `greenhouse-sim`: a Reduced-State TOMGRO or Vanthoor crop section names its parameter set by `parameter_set` and `parameter_set_version` (1 when left out). A set other than the model's published one is looked up among those the simulator keeps in its run store when a scenario is uploaded, and the upload is refused if the set is not kept. A run under such a set is told apart by the set's digest. A run's manifest answer gives `parameter_set`: its name, version, digest and the model version it was made for. Runs under the published sets keep their ids, checkpoints and replay digests. The scenario schema's `parameter_set` is a name rather than a constant. (#727)
- `greenhouse-sim`: a scenario's file carries the parameter set its crop runs, when that is not its model's published set, under `parameter_sets`: the set's file and each of its unpublished bases. An epoch's scenario file does too, so a worker, a resume and a fork run such a run from the store alone, even after the set is deleted. An upload carrying a set that the simulator keeps under the same name and version with other numbers is refused. (#728)
- `greenhouse-protocol`: `greenhouse_protocol.experiment` adds an episode's record (`EpisodeRecord`) and its published JSON Schema (`episode-record.schema.json`). The record holds an episode's place in its experiment, its run (condition, models with their versions, the weather's digest), its policy (the entry it was made from, with its settings' and files' digests), the software, its trace by decision and its outcomes. It also adds `Condition` and `PolicyEntry` as data, and `settings_sha256` and `delivered`, which make the record's digests. The change is additive: no existing record or schema changes. (#729)
- `greenhouse-sim`: `greenhouse_sim.experiment.record_episode` runs an episode and returns its record (`greenhouse_protocol.experiment.EpisodeRecord`). The record names its run's condition, models with their versions and weather's digest, the policy's entry with its settings' and files' digests, the software, and each decision with what it was given, what it gave, its receipt and its time. An `Episode`'s policy may be a `PolicyEntry`, made fresh when the episode starts, and an entry may name the settings that are its files (`files`). `Condition` and `PolicyEntry` are now the protocol's, the second extended with `make()`. No run id or episode digest changes. (#730)
- `greenhouse-protocol`, `greenhouse-sim`: an episode's record (`EpisodeRecord`) names, on its crop's model, the parameter set the run grew it with (`ModelRan.parameter_set`: name, version, digest and the model version it was made for), as the run's manifest answer gives it. The field is optional: records written before it still read, and no episode digest changes. (#733)
- `greenhouse-sim`: a crop model's parameter sets are kept and served at `/api/parameter-sets/{model}`.

  - **List** a model's sets, its published one first.
  - **Read** one at `/{name}/{version}`, with every value it resolves to.
  - **Compare** two at `/{name}/{version}/compare/{name}/{version}`.
  - **Download** one at `/{name}/{version}/file`.
  - **Save** one by POSTing its file without a version. It takes its name's next version, and the same numbers saved again are the version that has them.
  - **Upload** a file at `POST /api/parameter-sets/upload`. It is refused when the simulator keeps its name and version with other numbers.
  - **Refusals:** a value outside its range is refused by field. A published set's name is reserved for it. (#734)
- `greenhouse-sim`: an experiment of paired episodes. An experiment's file (`greenhouse_sim.experiment.paired.Experiment`, with its published `experiment.schema.json`) names a scenario, conditions, and policies with the seeds of their trials. `python -m greenhouse_sim.experiment run experiment.json --out results/` runs every policy at each of its seeds on every condition, each on a run of its own. It writes the file as given with its digest, a record per episode with its place, and the deliveries of the episodes asked. `python -m greenhouse_sim.experiment check results/episodes/N.json` runs a record's episode again from what it names and compares the digests. `greenhouse_sim.experiment` is now a package; its imports are unchanged. (#736)
- `greenhouse-protocol`: `benchmark`, a benchmark's measures as versioned definitions (`MeasureDefinition`, digested as their JSON with keys sorted) and an episode's scores (`EpisodeScores`, each value a number or `NotComparable` with its reason), with the class rule `refused_by_class` and their JSON Schemas (`measure-definition.schema.json`, `episode-scores.schema.json`). The first fifteen measures (heat given, temperature and humidity outside their bounds, device switches and hours run, actions by status, decision time and skips, a priced score, and the harvest as a prediction) are packaged under `measures/`. `measuring` holds the arithmetic they imply. No existing record, schema or digest changes. (#746)
- `greenhouse-sim` viewer: the setup builder edits crop parameter sets beside its rows. For the model the rows grow, choose one of its sets, compare it with the set it is based on, or download its file. Or edit a new version from it. Each parameter shows what it is, its unit, its range and its source, and a fixed one is read only with why. The simulator refuses a value outside its range by its field, and saves the set under its name's next version.

  `greenhouse-sim`: `GET /api/parameter-sets/{model}/schema` serves the schema of a crop model's parameters, as its `parameters.schema.json` publishes it. (#749)
- `greenhouse-sim`: `evaluation.instruments` adds the evaluator's instruments on the run an episode carried out (decision 0082): the house's air every minute, the heat given over any stretch to the second, each device's states with every switch at its moment and whether its loop or a command set it, and the harvest. `Instruments` gives each packaged measure's source as the series `greenhouse_protocol.measuring` takes. `experiment.carry_out_episode` gives an episode's record with the run it carried out, read once its policy has stopped (`Playback.run_carried_out`). `WholeHouse.controlled_through` gives the controller's levels through a stretch of a run. No record, digest, run id or schema changes. (#750)
- `greenhouse-sim`: an experiment's episodes are scored as each policy stops. `run` writes `scores/N.json` beside each record, on every packaged measure. `python -m greenhouse_sim.experiment score results/` runs each record's episode again and scores it only if its digest is the record's, saying why for any record it does not score. Until a benchmark exists, scores name none: the window is the whole episode, and the measures against a goal's bounds and the priced score are not comparable. No record, digest or run id changes. (#751)
- `greenhouse-protocol`: `EpisodeScores.benchmark` may be null, for an episode scored on no benchmark. Its schema says so. (#751)
- `greenhouse-sim` viewer: a run's crop parameter set is chosen in the new-run form of a scenario registered from a draft or a file: its own, or another of its crop model's that the simulator publishes or keeps. Another set runs as a scenario of its own, the same house under that set, listed beside the scenario as `<scenario>_<set>_v<version>`. Its run is told apart by the set's digest, and its manifest answer names the set. A packaged scenario's form names its published set and says why it runs that one alone. Its house runs under another once the builder has made a scenario of it.

  `greenhouse-sim`: `POST /api/scenarios/{id}/under/{name}/{version}` registers a scenario's house under another of its crop model's parameter sets as a scenario of its own; it refuses a packaged scenario (400). A scenario's summary (`GET /api/scenarios`) gives `parameter_set`: the set its crop grows with, and why its runs take no other, if they take none. (#752)
- `greenhouse-sim`: an installation, and a scenario's house, may describe its components in an optional `components` section: its cover's materials, what each wall faces (the outside, a corridor, headhouse or house at a constant or recorded temperature, or nothing), its floor and soil layers, its thermal, shading and blackout screens, and its heating pipe networks. A material is named from a catalogue whose values each have a source (`single_glass`, `concrete`, `soil`, `thermal_screen_cloth`), or given by its properties, each with its unit and range in the installation's schema. The `grid` and `whole_house` house air models refuse a house that describes any component, naming it. A house that describes none is written as before, and no run id changes. A service's answer schema no longer carries the `unit`, `source`, `range_from` and `fixed` keywords; the files' schemas keep them. (#753)
- `greenhouse-protocol`: three outside observation types, `outside_downward_longwave_w_m2` (the sky's downward longwave, W/m²), `outside_sky_temperature_c` (the sky's effective temperature, °C) and `outside_diffuse_radiation_w_m2` (the measured diffuse radiation, W/m²). `outside_heat_emission_w_m2` is documented as a pyrgeometer's net longwave. (#754)
- `greenhouse-sim`: a recorded weather may give the three in columns of those names, each refused outside its range (40 to 700 W/m², −110 to 60 °C, 0 to 1,500 W/m²); a weather that does not record one gives none, and a weather without them is read, written and digested as before, so no run id changes. A weather station may carry a pyrgeometer (`downward_longwave`), a sky temperature sensor (`sky_temperature`) and a shaded pyranometer (`diffuse_radiation`), which read only where the weather gives their quantity. No house air model reads them yet. (#754)

## 0.7.0 - 2026-11-06

A simulator's runs are now limited (P18, decision 0067): how many workers run at once, how
many runs wait, the free disk a run needs to begin and the bytes of the store, and for each
run its bytes, its worker's memory, and its CPU and wall time. A run refused for a limit is
answered with a 409 that names the limit and its figures. A run that passes one ends as
`failed`, keeping what it committed, and once the limit is raised it carries on to the digests
of a run never ended. A crop grown by area can be measured, with `canopy_sample` (decision
0062), and the viewer's design system has a reference page at `/qa/design` (P19). The rest are
fixes from the viewer's QA of 2026-11-04: one day number on every page, counted from 1; no
white flash between pages in the dark theme; the builder framing the whole house, and its
address following a saved draft; and clearer search, runs list, replay and info panel.

What breaks: `Simulator(workers=...)` is now `Simulator(limits=Limits(workers=...))`. With no
limit set, a server keeps at most 200 runs waiting and begins none with less than 2 GB of disk
free. No run id, digest or golden moves. Manifests, checkpoints and scenes keep their formats.
The published schemas only gain fields (`Observation.scope_id`, four observation types,
`canopy_sample` in a scenario), and what 0.6.0 wrote is still read.

- A simulator's runs have limits (`--limits <file>` and an option for each): workers at once, runs waiting (200), free disk before a run begins (2 GB) and bytes of the store. A run, a resume or a fork past one is refused with a 409 that says which and the figures. `Simulator(workers=...)` is now `Simulator(limits=Limits(workers=...))`. Workers run at a lower priority than the API. (#576)
- Added: a reference page of the viewer's design system at `/qa/design`, showing each token and component in each state. (#577)
- A run past a limit ends, keeping what it committed: at the commit past its bytes (`--epoch-bytes`), or where it stands past its worker's memory (`--worker-memory-bytes`, by default half the machine's, shared between the workers) or its CPU or wall time (`--epoch-cpu-s`, `--epoch-wall-s`). It is `failed` with the limit and the figures as its reason, and can be carried on once the limit is raised, to the digests of a run never ended. (#578)
- The setup builder's crop form starts from what the rows grow, and offers every crop model. (#585)
- Added: `canopy_sample`, a measurement model a manifest may choose for a crop grown by area: each scope's leaf area index and dry weights, with noise and bias. `Observation.scope_id`, optional, and four observation types. No packaged run changes. (#583)
- Fixed: a policy's context described a crop grown by area as grown by plant. (#583)
- Development: `uv run setup` installs Node 24 into the workspace's `.venv` when the machine's Node is missing or older, so a clone needs only uv before it. The machine's own Node is left as it is. (#591)
- viewer: the View panel says an idle view's frame time is that of the frames it last drew, rather than showing it beside "idle" as if current. (#595)
- viewer: a scenario search lists the scenarios whose name or identifier matches before those only whose description does, so Enter opens a scenario the search names. (#600)
- viewer: a house file uploaded or imported says it is a house file, with no run settings, rather than only opening. (#603)
- viewer: the start page's *Recent runs* always lists runs still being computed, and a run deleted leaves the keyboard's focus on the list's heading rather than the page's body. (#597)
- viewer: once a draft is saved, the builder's address is the draft's, so a reload opens the saved revision rather than the uploaded file or scenario it came from. (#605)
- viewer: a replay's short timeline ticks evenly (every 2 or 5 days), a fork's replay says when it is held at the newest moment computed until the fork reaches the moment it was made from, and a failed run's replay says why it failed. (#602)
- viewer: every panel counts a run's days from 1, as a replay's timeline does, so one page no longer shows two day numbers for one moment ("day 3, 12 h 00 min" beside "Day 4, 12:00" now reads "day 4, 12 h 00 min"); checkpoints are named by the day they begin. (#607)
- viewer: pages open dark in the dark theme, with no white flash between them, and the browser's own scrollbars and controls follow the theme on every page. (#610)
- viewer: the builder's view frames the whole house, however long, rather than a fixed pose that a large house runs off. (#609)
- viewer: the info panel no longer needs a scroll bar in a 1280 x 720 window on systems whose default font has tall lines, such as Noto Sans. Its line height is now the same whatever the font. (#613)
- viewer: a moment's day is named from 1 and a count of days is said as a count, so no page shows two day numbers for one day. The scene's status and the plant lab say "86 days in", QA mode says "1 day lived" and a replay says "41 of 120 days computed", where each said "day N" counted from 0. A plant's charts name the last day it lived from 1 ("on day 1" for its first), and QA mode's manifest names the opening day as the viewer opens on it ("opening on day 87"). (#616)

## 0.6.0 - 2026-11-05

A run is now kept (P17, decisions 0065 and 0066): a run store holds each run's days as
Parquet segments, checkpoints and commits, and a playback is a position over what it
holds. Runs are computed by workers of their own, several at once and with the rest
waiting, and they survive a server's restart: a run can be stopped, resumed from its last
commit to the same result, forked from a past moment and replayed on a timeline. The viewer
opens on a start page with the scenarios, the runs kept and the builder. A scenario is a
file to download and upload, as a house file is. A control policy has its port (P15,
decision 0061), in the simulator's process or over HTTP, with an experiment that steps a run
and a budget of forecasts. An epoch counts what it used (P18, decision 0067), and Reduced-State
TOMGRO grows the `tomgro_house` scenario, its numbers predictions and not validated.

What breaks: the run ids of a built or uploaded scenario with no equipment change, once and
with no migration: their runs kept stay listed and can be replayed or forked, and a resume is
refused. A packaged scenario's run ids and digests do not move. Scenes are written in schema 17, which
a viewer of schema 16 refuses, and `run_state.house_air` is no longer nullable. `POST .../stop` on an
ended epoch answers 409 and not 404, and a failed playback answers 409 and not 500. The viewer's own
address `/` is now the start page and `/view` the viewer, with `/?scenario=…` still opening it.
The builder's *Export* is *Download house file*. Manifests stay in format 7 and checkpoints in format
9, and what 0.5.0 wrote is still read.

- `greenhouse-sim`: a run's capability and goal context for a principal (`Playback.context`, `services.policy_context.run_context`, decision 0061): its sensors, heat meter and crop walk with their types and cadences; its devices; its heating targets with their ranges; its crop instances by row; when it carries each kind of action out; its gateway's limits; and the principal's grants. (#421)
- `greenhouse-sim`: a control policy's port on a run played back, in the simulator's process (`services.policy_port`, decision 0061). It is bound to one principal. It gives the run's context for that principal, the observations of its context's sources, the events with the parameters their types allow, and the principal's own plans and outcomes, through cursors of its own. It gives the principal's plans and cancellations to the run's gateway. (#423)
- `greenhouse-sim`: an experiment that steps a run for a control policy (`greenhouse_sim.experiment`, decision 0061). `run_episode` advances a scenario's run to each decision moment, gives the policy what reached its port since the last, and gives its plan's revisions through the port. It returns an `EpisodeSummary` with a digest of what the policy was given and gave. `Playback.step_to` works a held run out to a moment and moves its clock there in the caller's thread. Example 03 runs on the experiment, naming its devices and sensors from the run's context. (#425)
- `greenhouse-sim`: a control policy's port served over HTTP, for a policy in a process of its own (`python -m greenhouse_sim.api.policy_server`, decision 0061). It serves one scenario's run on loopback, under `/policy/v1`, and none of the local API's routes. Each request is authenticated by a bearer token, whose SHA-256 a credentials file keeps with its principal and role (`--new-credential kind:id` makes one). `greenhouse_sim.experiment` is public. (#428)
- `greenhouse-protocol`: `contracts.policy_client.HttpPolicyPort`, a policy's port over HTTP on the standard library alone, and `PortRefused`. (#428)
- **Added**, `greenhouse-sim`: a scenario's rows may grow Reduced-State TOMGRO (`crop_model: "reduced_tomgro"`, its section `ReducedTomgroCrop`: the `gnvman` parameter set, the `house_hours` driver profile version 1, and the canopy's height), by area on each row. Its state is kept in a checkpoint, and a run carries on from it. It takes no crop actions, and no crop work: a scenario that sets crop work for it, or whose canopy's top stands above the eaves, is refused when read. It has no plant ids, and draws nothing yet. A crop model's registration (`services.crop_models.CropRegistration`) declares `plants`, a `PlantAdapter`, or `area`, an `AreaAdapter`. `KeptState.plants` becomes `crop`, and `Growth.read` takes what a crop lived as well. The published schemas gain the model. (#432)
- **Added**, `greenhouse-sim` and viewer: a crop grown by area is drawn as a canopy over each row, scene kind `CANOPY` (scene schema 17): a see-through volume as tall as its canopy and as dense as the light its leaves take, marked as a proxy and its numbers as predictions. Reduced-State TOMGRO draws its rows so. A viewer of scene schema 16 refuses a schema 17 scene. (#433)
- greenhouse-sim: a policy's port can be opened under an information budget that names forecast providers. Persistence, the first, forecasts the outside air's temperature and relative humidity for each hour of the next day from the last day's readings, and `python -m greenhouse_sim.api.policy_server --forecasts persistence` serves it. Without a budget, a port gives no forecast, as before. (#439)
- **Added**, `greenhouse-sim`: a packaged scenario, the TOMGRO house (`tomgro_house`). It is the reference greenhouse's house, season, schedule and controller, its rows growing Reduced-State TOMGRO by area through a season, its house's air the whole house's. Its crop's numbers are predictions, not validated on measured data; the P14 roadmap documents what its season predicts. (#440)
- A run can be asked for at another seed (`&seed=7`): its weather, its sensors' noise and its crop's walk differ, and it is the same run again when asked again. A run at the scenario's own seed is unchanged. (#442)
- A played run is now kept on disk as the clock passes each day (observations, events, outcomes and a checkpoint), listed with its seed, status and progress, and still there after the producer restarts; a run can be started at a seed. The run store is under the state folder, where the epochs were counted. (#444)
- Example 05 shows a policy in a process of its own, knowing only a port's address and its token, steering a run over the network. (#449)
- The viewer opens on a page where a scenario is chosen from a searchable list, with the runs kept, a link to the builder and a link to the project's repository. The viewer itself is at `/view`; links with a query (`/?scenario=…`) open it as before. (#448)
- Choosing a scenario on the landing page opens its stored runs in a dialog, from which a run is started at a seed or removed. A run started over the API (`POST /api/scenarios/{id}/playback/start`, now with `&seed=`) is kept and listed, and a stored run is removed with `POST /api/runs/{run}/epochs/{n}/delete`. (#450)
- greenhouse-sim: a scenario can be written out as a file, with its layout and, if wanted, its recorded weather, and read back as the same scenario. No run id, digest or manifest changes. (#455)
- greenhouse-sim: the API downloads a scenario as a file (`GET /api/scenarios/{id}/file`) and uploads one (`POST /api/scenarios/upload`); an uploaded scenario is kept beside the run store and registered again when the simulator starts on it. No run id, digest or manifest changes. (#456)
- A run can be asked for over the API (`POST /api/scenarios/{id}/runs`) and is executed in the background by a worker process, up to a limit, with the rest queued; several runs of one scenario can be computed at once, and an epoch being computed can be played over what is computed so far. (#457)
- The builder offers a scenario it has run as a file to download, with or without its recorded weather. (#462)
- The viewer has a Home button at the top left that opens the landing page, and no longer shows the line that says which scenario is shown. (#463)
- The setup builder keeps a draft's run settings, and ends in *Save and go back* or *Save and start a run*. (#464)
- The setup builder opens a scenario the simulator has registered from a file, at `/builder#scenario=<id>`. (#466)
- The start page uploads a scenario file, which opens in the setup builder. (#467)
- A run left `running` by a producer that crashed is found when the simulator starts and listed as `interrupted`. (#468)
- A stored run can be replayed at an address that names it: a timeline over what is computed, day by day, with play, pause, a pace, and following the newest day while a run is still being computed; the landing page links each run to its replay. (#471)
- `POST /api/runs/{run}/epochs/{n}/resume` carries on a run that was interrupted by a crash, from its last committed day, to the same result as a run that was never interrupted. (#470)
- The landing page shows how many runs are kept and the size of their objects. (#473)
- The landing page's *Contribute* button shows GitHub's mark. (#472)
- viewer: following a run with a field other than the climate drawn no longer stops the drawing while the run's clock goes on. (#475)
- viewer: following or replaying a run of a house with no equipment no longer says that each moment cannot be drawn: the view draws no air field. (#477)
- viewer: a scenario file refused at upload says why in plain words, in the warning colour. `greenhouse-sim`: the refusals of `POST /api/scenarios/upload` are worded accordingly; their status and fields are the same. (#479)
- viewer: a replay says so when a move is refused because its place in the run is gone, and that reloading opens it again. (#480)
- viewer: closing a scenario's dialog with Escape no longer opens the list of scenarios over the page. (#482)
- A change can be asked of a running stored epoch over the API, and a position over an epoch says the plan its changes make. (#485)
- A stored run can be forked from a past moment, in the same or another layout, over the API; the fork names its parent and instant, computes nothing before its inherited state and leaves the run it came from served. (#486)
- A replay offers *Fork from here*, its panels make forks of what they change or say why they cannot, and it draws the changes given to the run at their moments. (#487)
- viewer: in a replay with a field other than the climate drawn, a change in the panels forks from the moment on the timeline, not from the run's start. (#497)
- viewer: the start page and a scenario's dialog show a run's progress and status as it is computed, without a reload. (#478)
- A scenario built in the builder or uploaded from a file now runs, resumes and forks in a worker under its own weather and site, with an epoch carrying its scenario's file and pace in the store. A run of a draft opened from a scenario file keeps that file's site and weather unless it asks for others. (#494)
- viewer: a replay says a moment one way, in its panel and on its timeline. (#500)
- viewer: the builder has a Home button. (#503)
- viewer: a scene that cannot be drawn says so without "before day one"; the builder's run step asks for a seed; the builder's import words its refusals plainly. `greenhouse-sim`: the refusals of an installation file are worded accordingly; their status and fields are the same. (#505)
- viewer: the runs dialog starts each run on a worker, several at once from one scenario, and opens its replay at the newest computed day; a built or uploaded scenario still runs by its playback.

  viewer: a worker's run has Stop and Resume in the runs dialog and on the landing page; deleting a running run says which and what to do, without the run's identifier.

  viewer: a run with files missing is listed as Damaged, with no replay to open; it can still be deleted. (#495)
- viewer: a scenario opened from the start page, and a replay, start with the house framed. Addresses from before the start page (`/?scenario=x`) open as they did. (#498)
- viewer: a replay's Play is disabled at the run's end, its legend drops "not computed yet" on a finished run, and its timeline always labels the end. (#504)
- viewer: closing a scenario's dialog leaves the start page's bare address, and an address naming a scenario the simulator does not have says so. (#506)
- viewer: a fork's row in the runs dialog and on the start page says what it came from. (#508)
- viewer: a built or uploaded scenario runs on a worker too: from the runs dialog and from *Save and start a run*, which opens its replay at the newest computed day, with Stop and Resume; the builder's note says when a draft from a file keeps its weather and site. (#509)
- A house with no equipment has a climate run: it offers the `climate` field, the viewer draws it in the sun's light, and its house air is reported, so `run_state.house_air` is no longer nullable. A packaged house's run ids and sensor readings are unchanged; its sensors still read its own airflow, not the climate drawn. (#511)
- A replay left open while the simulator starts again says so, rather than still reading "Running" and asking for its position once a second. (#516)
- The house air's line says "mixing…" when it shows an earlier moment than the one drawn. (#519)
- At a run's end the fork panels of a replay say why they make no fork, and offer none. (#520)
- A disabled button in a replay or on the start page looks disabled. (#521)
- A fork's timeline labels where it begins. (#524)
- The runs dialog drops a refused deletion's message once the run has been stopped or resumed. (#525)
- The runs dialog's Close gives the keyboard focus back to the search. (#528)
- Fixed: resuming a run just after a live playback ended it could be refused, with the run going back to interrupted, because the old playback's lease thread took the lease; and a run just ended could refuse a resume for up to 5 s. A lease now names its holder, and a thread writes only its own. (#530)
- A replay's schedule counts its days as its timeline does. (#523)
- The note under the levels set in a replay names them in words. (#527)
- An epoch says what it used and why it failed: `GET /api/runs` gives the days computed, CPU seconds, peak memory and, for a failed epoch, its reason, from a report beside its manifest that is in no digest. A list of 1,000 runs that have one takes under 1 s rather than about 30 s. Epochs kept before this are listed as slowly as they were until `python -m greenhouse_sim.usage_reports <folder>` has given them their reports, once; it changes no other file, and leaves their CPU seconds and peak memory absent. A list now sees a lost commit, checkpoint or day but not a single file inside a day's folder, which opening the epoch or asking it to resume refuses in words. (#526)
- A request whose client has gone stops working, what it worked out kept, and a drag of a replay's handle sends one seek at a time. (#533)
- A far seek in a replay shows the house's air at once, with the same run all off arriving after it, and a seek to a day's end no longer works that day from the run's start. `GET .../climate/house` takes `&all_off=0`. (#534)
- Fixed: a run's date in the lists is its local date, not its date in UTC. (#535)
- Fixed: the rows of a list of runs line up, their bars one width and their controls in columns. (#536)
- Fixed: resuming a run with no pace named keeps the pace it was asked for, instead of computing it as fast as it goes. (#537)
- Fixed: a fork whose parent was deleted no longer links to it. A position's state gains `parent_kept`. (#539)
- Fixed: a level set in a replay is read beside what the run has, rather than a slider at full beside "off". (#541)
- Fixed: a fork in another layout says so, on the replay's header and in the lists of runs. (#543)
- The viewer draws its green cube and axes only on the empty grid, no longer behind a scene that
  could not be drawn or is still on its way. (#548)
- Fixed: a run left computing by a server that was killed can be stopped. *Stop* asks its worker through the run store; the run reads *Stopping* until the worker's next look, up to a day's work when it runs freely, then *Interrupted*, and can be deleted or resumed. `POST .../stop` on an epoch that has ended now answers 409 and not 404, and a stored run says `stopping`. (#531)
- Fixed: a run whose playback is paused reads Paused in the lists, not Running. `StoredRun` gains `paused`. (#546)
- Fixed: the View panel, folded, could open moved 298 px to the left and covering the stripe that folds it, after a reload, a resized window or a change in its readings while folded. (#550)
- Fixed: a replay of a fork made in the middle of a day opens at the moment it was made from, not at that day's start. (#538)
- Fixed: a replay's keys and day buttons, pressed faster than the answers, move from the moment last sought, and the timeline's handle moves at once. (#542)
- Fixed: at a phone's width the builder's page fits its window, with the house drawn under its forms. (#544)
- Fixed: a finished run that lost its last commits read as whole, with a replay saying Finished. It now reads Damaged and its address says it cannot be replayed. (#552)
- Fixed: a playback that failed kept its scenario from starting again, and a restart left an epoch running with no worker. A start or a restart now plays the run again as its next epoch, and the epoch that failed keeps its reason. (#553)
- Fixed: deleting a stored run could answer 500 as a replaced playback's thread ended in failure. (#553)
- The viewer's panels blur what lies behind them, so that a label over the scene no longer reads
  through a panel. (#549)
- `greenhouse-sim`: two processes claiming one epoch, however they interleave, leave exactly one working it: the run store gains `create`, an object made unless it exists, and a claim left by a crash expires and blocks no one. (#545)
- viewer: the start page lists the latest saved drafts in its *Build a scenario* card, each opening in the builder at its own address, `/builder#draft=<id>`. (#558)
- viewer: in a replay, a panel's fork button names the moment it forks from when the transport reads another, as while the climate field is on its way. (#559)
- `greenhouse-sim`: a built or uploaded scenario with no equipment now has its sensors read its climate run, not its stated airflow, and its run is named as a climate run. **The run ids of these scenarios change**, once, and there is no migration: runs kept under the old ids stay listed and can be replayed or forked, and a resume of one is refused, its run to be asked for again as a new epoch. A scenario file that states a prescribed airflow still offers that field, but its sensors do not read it. The run ids, digests and records of packaged scenarios do not change, and the sensor lab keeps its prescribed gradient. (#560)
- `greenhouse-sim`: a playback that failed answers its readers 409 with why, in place of a 500 with no words, and no longer makes `GET /consumer/v1/runs` a 500 for every scenario: that list leaves it out. The failure is logged once, as it happens.

  viewer: the panel of a run played back says why it failed, and offers to play it again. (#561)
- `greenhouse-sim`: a run waiting for a worker survives a restart, in its place, with its pace and its scenario; a worker left computing by a server that was killed counts against the limit of the next. (#556)
- A stop now ends a run the viewer's playback plays, paused or not, with what it committed, so that it can be deleted or resumed. The runs dialog's refusal to delete follows its row and goes once it no longer applies. (#563)
- Changed: the seed in a new run's form says that empty is the default, the scenario's own seed, and that the same scenario then gives the same run. Its placeholder has a colour of the theme's, at 6.53:1 in dark and 4.76:1 in light. (#564)
- Changed: *Fork from here*, its levels and a heating target set in a replay say what a fork does and ask for confirmation before making the run. The fork and the moment it takes are as before. (#565)
- The replay of a run a playback holds reads Paused, as the runs list does, and says what holds it. Neither it nor the replay of an interrupted or failed run offers Play at the frontier, where nothing comes. (#566)
- Added: a run can be deleted from the start page's Recent runs, with the two steps and refusals of the scenario's dialog. While the control asks, the keyboard is on *Keep it*, and goes back to Delete afterwards. (#567)
- Fixed: a house file, what the builder's *Export* wrote, uploaded from the start page opens in the builder to be given its run's settings, and a scenario file given to the builder's *Import a file* opens with its settings. (#569)
- Changed: the builder's *Export* is now *Download house file*, and its file is `<id>.house.json`. A file of the earlier name is still read. (#569)
- Fixed: a house file whose draft is kept says that its identifier must change to save it, and a file of neither kind is refused in plain words, with no field names. (#572)

## 0.5.0 - 2026-10-30

A scenario's run is the one simulator (decision 0059): the engine's day,
its world, its model contracts, its simple models and its checkpoints are
removed, and so is the viewer's live mode; the examples, the ground truth
and the accuracy report read a scenario's run. Each part of a run is a
model chosen by name and version from a registry (P14, decisions 0054 and
0055): the weather, the house's air (`grid` or `whole_house`), the
sunlight, the sensors, the controller (`loops` or `none`), the crop and its
walk; a piece of equipment is known by what it can do, and drawn as one
kind of entity. A run is acted on through its gateway (P13, decision
0046): a plan's crop actions among its others, carried out by a crew at the
earliest instant each can be, which the viewer gives a followed run as its
plan and its timeline shows. The protocol's first action format is
removed, and a control policy's port is added (decision 0061). A crop
model declares how it grows (decision 0062): a crop's scopes, the light
above them, a crop grown by area, and Reduced-State TOMGRO, the first
published model grown so, not yet chosen by a scenario. Every run's
identity changes. Scenario manifests are written in format 7,
checkpoints in format 9 and scenes in schema 16; manifests in formats 1 to
6, and checkpoints in formats 2 to 8, are still read.

- `greenhouse-sim`: a run's crew (P13.6, decision 0046). A simulator may
  be given one, `Simulator(crew=Crew(hands=..., durations_s=...))`: so
  many hands, each crop action holding one for as long as its kind takes.
  A plan's crop actions are then on time, late, missed, carried out by
  their fallbacks or cancelled with what waits for them, by their rules,
  the same way run after run. The run says when it carries each kind out
  (`RunExecutor.earliest`): a level at once, a target on the minute, and
  crop work at the next day's start. So its gateway starts a window's, an
  as soon as possible or a late crop action there, rather than refusing
  it. A crop action's outcome finishes its kind's time after it starts.
  Without a crew, every run is as it was.

- `greenhouse-protocol`: a gateway starts each action at the earliest
  instant it can (P13.6, decision 0046). An executor may say the earliest
  instant from one on at which it carries out a kind
  (`contracts.execution.SaysWhen.earliest`), and the reference gateway
  starts a window's, an as soon as possible or a late action there, rather
  than at an instant the executor would refuse. It also keeps to the
  executor's `capacity`: each assignment holds one of its hands from its
  start for as long as its kind takes at the longest, so an action no
  hand is free for by its deadline is late, by its `on_late`, decided at
  that deadline. An action is sent no earlier than its executor's lead
  time before its start, which is reserved, holding its hand, meanwhile.
  A window its executor honours no instant in, or an as soon as possible
  action it honours none for from then on, is refused at once; one already
  past is late, by its rule. `check_executor` holds what an executor says
  to what it honours, bounded or not. `InMemoryGateway.next_moment` says
  the next instant it has something to do. `MemoryExecutor` takes a
  `capacity`. An executor that does not say when, with unlimited
  capacity, is dealt with as before.

- viewer: a scenario whose rows grow the simple crop draws its crop as it
  stands at the moment of its run, as it draws the organ crop, once a day
  has ended: each plant a cylinder as tall as its stem stands, in place of
  its transplants, and, selected, its numbers in the inspector (its age,
  height, trusses, fruits, ripe fruits and harvest) (P14.3).
- `greenhouse-sim`: the simple crop is a rung of the run (P14.3, decision
  0035). A scenario whose rows grow it grows it in its run, a day at a
  time, from each day's mean air temperature in its house, by its settings
  and seed: for the same temperatures, its plants are the engine's day's.
  - Its crop's scene (`GET /api/scenarios/{id}/crop`) draws its plants as
    they stand, each with its numbers; the light on its plants
    (`GET /api/scenarios/{id}/climate/plants`) is read with their crowns as
    tall as they stand that day.
  - A checkpoint keeps its plants, with the values the model keeps for
    them, and the days they lived (`models.crop.state`); a run carries on
    from it, and one whose plants could not be its run's is refused. The
    replay's probes digest its plants.
  - The crop part has a contract, `CropRung` (`biology.crop_contract`),
    which the organ crop (`core.crop.OrganRung`) and the simple crop
    (`core.simple_crop.SimpleRung`) keep, and `RunCrop` is built with one.
    The simple model's day takes the day's mean air temperature, the one
    thing it reads.
  - The simple crop's version is 2, so the run ids of the scenarios that
    grow it change, in this release; a checkpoint of one of them made
    before is refused, naming the crop.
  - It delivers records to a consumer as the organ crop does (P10.4). The
    daily walk at noon counts each plant's fruit as the engine's sensors
    do, those not harvested and the ripe ones, estimates the ripe ones'
    mass and measures how tall its stem stands, with the scenario's walk
    errors. A harvest round is an event per plant picked: its fruit, and
    the mass it added to the plant's harvest.
  - A plant of the simple crop has no structure to list
    (`GET /api/scenarios/{id}/crop/{plant}` is not found for it), and its
    root zone empties as the model has it, since nothing waters it in a
    run.
- `greenhouse-sim`: a scenario's configuration holds its crop model's
  parameters and its crop walk's each in a section of their own (P14.3,
  decision 0054), in place of the 21 settings at its top:
  `ScenarioConfig.crop`, the parameters of the model its rows grow,
  `SimpleCrop` or `OrganCrop`, told apart by their `kind`
  (`scenarios.crop_parameters`); and `ScenarioConfig.crop_walk`, the
  walk's three measurement noises. A configuration given its crop model
  alone takes that model's parameters. `ScenarioConfig.simple_crop` gives
  the settings the engine's day grows the simple crop by: its crop's, or
  the simple crop's defaults where its rows grow the organ crop. A
  manifest's section of the organ crop takes no parameters, and a format 4
  manifest of organ rows leaves out the simple crop's settings it wrote.
  A configuration given those settings at its top, as one written before
  holds them, reads them into their sections, the simple crop's left out
  where its rows grow the organ crop. They are read from the sections:
  `config.water_capacity_ml` becomes `config.simple_crop.water_capacity_ml`,
  and `config.height_noise_cm` `config.crop_walk.height_noise_cm`. The run
  ids change with it, in this release, with P14.2's change below.
- `greenhouse-sim`: **every run id changes, once in this release** (P14.2
  and P14.3, decision 0054).
  A run's identity now covers the model each part of it runs and that
  model's version, so that a model whose numbers change makes other runs:
  the same request names another run than before, for every packaged
  scenario. A consumer that kept run ids, or records keyed by them, finds
  them under new ids. Each registered model has a version, 1 for all
  today. `GET /api/scenarios/{id}/manifest` answers each part's model and
  version, `{"model": …, "version": …}`, and QA mode shows them.
  Checkpoints are written in format 5: each part's model, its version and
  its state, the organ crop's plants and the days they lived under
  `models.crop.state`. A checkpoint made with another model or version of a
  part is refused, naming the part, a run under another weather than its
  scenario's having that weather's model. A format 5 checkpoint names
  every part's model; formats 2 to 4 are still read, as made with the
  first version of each model, a format 4 checkpoint's plants as its organ
  crop's state.

- `greenhouse-sim`: a scenario's manifest names the model each part of
  its runs runs, from a registry (P14.1, decision 0054). Manifest format 5
  adds `models`: for the weather, the air field, the crop and the crop
  walk, a model by name and its parameters, checked by that model's
  parameter model (`scenarios.registry`); a part left out runs its
  default. The weather, the airflow, the simple crop's settings and the
  walk's measurement noises are no longer written at a manifest's top, and
  format 4 manifests are migrated so. A section gives its
  parameters if its model has one with no default, as a recorded
  weather's file, and the published schema now requires them.
  `GET /api/scenarios/{id}/manifest` answers `models`, each part's model
  by part, and QA mode shows them. No run changes: every run id is the
  same. The packaged scenarios' versions change with their rewritten
  manifests, so a checkpoint of a packaged scenario downloaded before is
  refused on upload, as one of another version of its manifest is.
- viewer: the builder's inspector shows a number to twelve significant
  digits, so that a float's rounding no longer shows, as in the starting
  house's rows' origin, 2.4000000000000004. A value left as it is still
  sends nothing, and the simulator keeps it exact.
- `greenhouse-sim`: a playback's run carries out the crop actions given to
  its gateway (P13.5, decision 0046), through `Playback.submit`. A harvest,
  a lowering, a leaf removed or an inspection is carried out at the start
  of a day after its first, given by the time the clock reaches it; one
  waiting for another at that instant is done after it, that day. The gateway
  refuses the rest at once, in the run's words: watering, because its
  organ crop has no water in its root zone, and any other moment. Each
  action is done once its day is worked out, with the effect the crop gave
  it, or refused in the organ model's words. Each one done makes an event
  of its own, which names it and which its outcome names. The crop work's
  harvest events count the harvest round alone.
- `greenhouse-sim`: who may act on a simulator's runs is an authorisation
  it is given (P13.4, decision 0052): a file the server reads,
  `--authorisation <file>`, as the protocol writes the record, or else the
  local operator's, who may do every kind. The local API acts as the local
  operator; an action it may not do is refused, saying who may not do
  what. A simulator given another while its runs play has each playback
  enforce it from its clock on, recorded beside each plan
  (`Playback.plan`); an action whose rights are withdrawn before it falls
  due is refused then.
- `greenhouse-protocol`: an executor may say why it refuses
  (`contracts.execution.ExplainsRefusals.why_not`): a kind it does not
  carry out, or an instant it does not honour. The reference gateway adds
  those words to its own refusal, and `check_executor` holds them to the
  executor's kinds and the instants it honours. An execution report may
  name the event its action made in the run's records
  (`ExecutionReport.event_id`), if the action started, and the gateway's
  outcome names that event too. Both are additive (P13.5, decision 0046).
- `greenhouse-sim`: a run's plan holds crop actions (P13.5, decision 0046):
  a harvest, a lowering, a leaf removed or an inspection, at the start of a
  day after its first, on an organ crop. Any other moment is refused, in
  the run's words, and so are a plant it does not have and a lowering to a
  head room on a plant with no wire. After that day's crop work, the crop
  carries them out in the plan's order, and keeps what each did
  (`RunCrop.worked_on`). A run with crop actions has an identity of its
  own. Every other run keeps its id, replay digest and kept opening day. A
  crop takes over another's days, or a kept state's plants, only as far as
  their crop actions agree.
- `greenhouse-sim`: the organ crop carries out the protocol's crop actions
  (P13.5, decision 0046): a harvest of one fruit, one truss or every ripe
  fruit, a lowering by internodes, by centimetres or to a head room under
  the plant's wire, and a leaf removed, each as the organ model's own
  operations, with its effect: the fruits picked and their mass, how far
  the top came down, the leaf removed (`core.crop_actions`). The plant
  lab's scheduled actions and a scenario's crop work are carried out so,
  with every plant, run id and kept opening day as before. The lab refuses
  a scheduled action that names no organ. The organ model's `PlantAction`
  is renamed `PlantOperation`, and so is its definition in the plant
  schemas; its events' `action` field and kinds are unchanged.
- viewer: the main view, and a sensor camera's picture, are drawn only when something changes (decision 0053), not frame after frame: a still page draws nothing and answers input at once, and the HUD's frame rate reads "idle" while the view stands still. (#361)
- `greenhouse-sim`: a device's effect on the air is read from what it can do, its capabilities (`world.capabilities`: `MovesAir`, `Heats`, `Dries`, and `WasteHeat`), never from its kind (P14.5). The source terms, the house's heating, the heat log, the controller's loops and the builder's findings read them, so a device made of these capabilities needs no change to the climate. `climate.sources.source_terms` takes any `Device`, and `climate.jets.jet_velocity` takes the air a device moves (`MovesAir`) in place of a fan. No run changes. (#370)
- `greenhouse-sim`: each crop model is registered with all that tells it apart (decision 0055, P14.6): `services.crop_models.CROP_MODELS`, by the registry's name. That covers its rung, its checkpoint state and what no run of it reaches, how its plants are drawn, how a walk measures a plant and what a harvest picked, what a replay reads, and whether it takes the run's own crop actions (`takes_crop_actions`). The services ask it, rather than branching on the crop's model. `CropState` and `SimpleCropState` move from `services.checkpoints` to `services.crop_models`. No run changes. (#372)
- `greenhouse-sim` and viewer: the scene draws every device as one kind of entity, `EQUIPMENT` (scene schema 16), known by what it does: its shape; its colour while running, which is that of what it is for; its kind (`device_kind`), what it is for (`does`), and each capability's rating under the capability's name (`moves_air_m3_s`, `heats_w`, `dries_kg_h`, `gives_off_heat_w`). The `FAN`, `HEATER` and `DEHUMIDIFIER` kinds are gone. The viewer draws, names, categorises (moving air, heating, drying) and lists a device by these, so it shows a kind of device it was not built with (P14.5). (#371)
- `greenhouse-sim`: a kind of equipment is a class and its registration (P14.5, decision 0055). Each kind is a class of `world.equipment.EquipmentPiece` (`Unit` for a box on the floor), registered with `register_equipment`. A layout reads each piece by the kind it names, among those registered. A kind not registered is refused, naming those that are, and a piece its kind refuses gets its kind's own reasons. The packaged kinds, their files and run ids are unchanged. (#373)
- greenhouse-sim:
  - `/actuation/v1` gives, revises, cancels and reads a played-back run's plans as the local operator, and lists its actions as they stand.
  - `POST /api/scenarios/{id}/playback/start` takes `hold=true`, to give a plan before the clock moves.
  - `POST /api/scenarios/{id}/playback/targets` is deprecated. It is now an alias that gives the plan `targets` its next revision.
  - A plan holds at most 1,000 occurrences. (#375)
- greenhouse-sim: a crop action refused because the crop's model takes none now names the model as it is registered: "…with the simple model, which takes no harvest", where it said "the simple daily model". Whether a run takes crop actions follows the crop model's registration (`takes_crop_actions`). (#376)
- `greenhouse-sim`: the sunlight (`haurwitz_erbs`) and the sensors (`sampled`) are parts with a model each, which takes no parameters (P14.6). A run's identity and its manifest name them, so every run id changes again, in this release with P14.2's and P14.3's changes. Checkpoints are written in format 6, naming them. Format 5 is still read, its sunlight's and sensors' models taken at their first version. (#374)
- `greenhouse-sim`: a layout given a piece of equipment as an object, rather than written out, refuses one whose class is not the kind registered under its name, as it refuses one written out. An object of an unregistered class was accepted, and then written in a form no layout reads back, or read back as another class. (#378)
- `greenhouse-sim`: the house's air is a part with two models (P14.6): `grid`, cell by cell beside the whole house, the default and what every run had; and `whole_house`, the whole house alone, drawn the same in every cell, which works out no air cell by cell. Manifests are written in format 6, the house's air's settings in `models.house_air` rather than `climate` at the top; format 5 is still read, as the grid. Checkpoints are written in format 7; formats 5 and 6 are still read. Every run id changes again, in this release with P14.2's, P14.3's and the sunlight's and sensors' changes. (#377)
- viewer:
  - While following a played-back run, the Equipment, Openings and Targets panels steer that run through its gateway, as the local operator's plan `viewer`, and say why when the run refuses a change. Before, they made the drawn run another run.
  - The dev and preview servers forward `/consumer` and `/actuation`.

  greenhouse-sim: the playback's state lists the levels its run was given (`commands`), beside its target changes. (#385)
- viewer: the timeline of a followed run has a plan lane: each action its plans had due in the window, drawn and listed with what became of it and why (executed, late, refused, missed, cancelled, superseded), and what is still to come. (#386)
- greenhouse-sim:
  - A run's crop actions can be asked for in its address: `&crop=seconds:plant:kind:what`, for every crop action the protocol has.
  - The playback's state lists the crop actions its run was given (`crop`).

  viewer: on a followed run, the selected organ offers the plant lab's actions (remove a leaf, harvest a fruit or its truss, lower the stem). Each is given to the run's plan and drawn once the run has carried it out. (#387)
- `greenhouse-sim`: the controller is a part with two models (P14.6): `loops`, the climate controller's loops (P11), and `none`, the default, a house whose devices run by their commands alone. Manifests are written in format 7, a controller in `models.controller` rather than `control` at the top; format 6 is still read. Checkpoints are written in format 8; formats 5 to 7 are still read. Every run id changes again, in this release with the other P14 changes. (#389)
- greenhouse-sim:
  - A scenario's climate controller can now run its vents in stages, opening each the moment the house's air passes its edge and closing it the moment the air falls back below that by the band, with its fans running from a chosen stage. A command to a vent or fan takes it over. Runs with a heating loop alone are unchanged.
  - Checkpoints are written in format 9, which keeps the vents' stage. Format 8 is still read. (#390)
- greenhouse-sim:
  - A scenario's climate controller can run its dehumidifier by a relative-humidity target, switching it at the moment the air crosses its band.
  - The controller also cracks the vents for the air's water, only while the heater is off and the outside air is drier.
  - Checkpoints in format 9 keep the dehumidifier's state.
  - Runs without a dehumidifying loop are unchanged. (#391)
- greenhouse-sim: the plant lab's actions are the protocol's crop actions; `&act=` takes every crop action the lab carries out, refusing the rest by name. (#394)
- **Breaking**, `greenhouse-sim`: `SimulationEngine.apply_actions`, `ActionExecution`, `SimulationEngine(executor=…)`, `greenhouse_sim.executor` and `greenhouse_sim.actions` are removed (P13.9). A run is acted on through its gateway, with a plan of `greenhouse_protocol` actions (`/actuation/v1`). The engine's day still advances and observes a world. (#395)
- greenhouse-protocol: **breaking.** The first action format is removed: `greenhouse_protocol.action` (`RequestedAction`, its four types, `ActionResult`), `greenhouse_protocol.execution` (its `ActionOutcome`, `ExecutionStatus`), `contracts.execution.ActionExecutionAdapter` and `enums.ActionExecutorType`. Give a run's gateway a `Plan` of `greenhouse_protocol.actions`, and read what became of each action as an `outcome.ActionOutcome`. `ActionNotExecutable` stays. (#396)
- greenhouse-sim and viewer: **breaking.** The live mode is removed (decision 0059):
  - `GET /api/scenarios/{id}/live` and its POST commands (play, pause, step, reset, speed);
  - `greenhouse_sim.services.live`;
  - the API's `--seconds-per-day` option, and `Simulator(seconds_per_day=)`.

  Follow a scenario's run as it is played back instead (`/api/scenarios/{id}/playback`, or `?scenario=<id>&follow=1` in the viewer). A `?live=<id>` address opens it. (#399)
- **Breaking**, `greenhouse-sim`: ground truth describes a run (decision 0059). `greenhouse_sim.ground_truth.ground_truth(simulator, run, until_s, named=None)` gives what a run's sensors and its crop walk truly measured, reading by reading (`TrueReading`, in place of `PlantTruth`). `observation_accuracy(observations, truth)` scores a run's observations against it, a wind direction the shorter way round, and its report names the run. (#401)
- **Breaking**, `greenhouse-sim`: the engine's day is removed (decision 0059). Gone are:
  - `SimulationEngine` and `world_builder`;
  - `GreenhouseWorld`, `GreenhouseEnvironment` and `PlantModelState`;
  - the world checkpoints (`greenhouse_sim.checkpoints`);
  - the model contracts (`biology.contract`, `environment.contract`, `sensors.contract`);
  - the simple models (`SimpleTomatoModel`, `SimpleEnvironmentModel`, `SimpleSensorModel`);
  - `scene_snapshot`.

  A scenario's run is the one simulator. Play it back and read its records through the local API's consumer interface, as the examples do. (#404)
- **Breaking**, `greenhouse-sim`: the simple crop's settings lose `air_temperature_bounds`, `humidity_bounds`, `soil_moisture_noise_pct` and `air_temperature_noise_c`. An older manifest or configuration that holds them still reads, and they are dropped. The simple-crop scenarios' run ids change. (#404)
- **Changed**, `greenhouse-sim`: a crop model's registration (`services.crop_models.CropRegistration`) declares what it does: its per-plant adapter (`plants`, a `PlantAdapter`) and the run's own crop actions it takes, by kind (`crop_actions`, replacing `takes_crop_actions`). The run routes crop actions by those kinds. `services.crop.of_organs` replaces `is_organ`. (#406)
- **Changed**, `greenhouse-sim`: a run's crop keeps its days in `core.crop_days.CropDays`, which `core.crop.RunCrop` now builds on, with its plants grown by `PlantGrowth`. `KEPT_DAYS`, `CropDone` and `DayWork` are imported from `core.crop_days`. (#409)
- **Added**, `greenhouse-sim`: a crop's scope (`world.scopes`): a row of the crop rows with its cultivated area and its floor kept apart, and the explicit conversions of a quantity between them (decision 0062). (#412)
- **Added**, `greenhouse-sim`: the sun's light above a scope's canopy (`solar.scopes.ScopeLight`), at a moment and hour by hour, which a crop grown by area is driven by (decision 0062). (#414)
- **Added**, `greenhouse-sim`: a crop grown by area (decision 0062):
  - its contract (`biology.area_contract.AreaRung`, `DayCourse`);
  - the first driver profile (`core.drivers.HOUSE_HOURS`, version 1);
  - the run's crop of it (`core.area_crop.AreaCrop`).

  `world.scopes`' `ScopeKind` and `AreaBasis` move to `domain.scopes`. (#415)
- `greenhouse-protocol`: a control policy's port (`contracts.policy`, decision 0061). The `CapabilityContext`, `InformationBudget` and `Forecast` records, with their JSON Schemas; the `PolicyPort` contract, its `/policy/v1` routes, its allowlist of what a policy reads, and `check_policy_port`; the `Policy`, `Delivery` and `Decision` an experiment's runner steps a policy with; and an in-memory reference (`contracts.memory_policy`). The consumer interface's batch rules also cover a fourth log, the forecasts (`ForecastBatch`). Nothing existing changes. (#419)
- **Added**, `greenhouse-sim`: Reduced-State TOMGRO as a crop grown by area (`biology.tomato.tomgro`, `core.tomgro_crop.TomgroRung`), agreeing with Oliveira et al.'s implementation on its reproduction's drivers. It is not yet chosen by a scenario. (#416)

## 0.4.0 - 2026-10-24

The setup builder (P12.0 to P12.3): a greenhouse's installation drafted
from a form or copied from a scenario, assessed as it is edited, its
equipment, sensors, doors, vents, zones and fixtures placed many at a time
and set in an inspector, kept as drafts with their revisions, exchanged
as a file, and run as a scenario of its own, in the viewer's `/builder`.
One format for acting on a greenhouse (P13.1 to P13.3, decision 0046):
the protocol's actions, plans, authorisation and outcomes, with a run's
gateway and its executors held to conformance checks; a run carries out a
plan, and a playback is its run's gateway, whose outcomes a consumer reads.
A simulator owns its scenarios, runs and playbacks (decision 0048), and
the viewer's panels fold to a stripe and sit in cards by topic. Scenario
manifests are in format 4, which holds a house as an installation, and
checkpoints in format 4, which keeps a run's plan; manifests in formats 1
to 3, and checkpoints in formats 2 and 3, are still read, and every
checkpoint's identifier changes. The reference greenhouse's and the
tomato compartment's runs have new identities, their posts off the pipe
rails (#302); every other run keeps its own. The protocol's records for
acting are new and additive; its older action and execution names are
deprecated, and still read.

- `greenhouse-sim`: a playback is its run's gateway (P13.3, decision
  0046). It holds its run's plans in the protocol's reference gateway, on
  its clock, with the run as the executor (`services.gateway`). An action
  joins the run's plan as soon as it is given, its records are worked out
  again from its moment, and its outcome is written as the clock passes
  it. The run refuses what it cannot carry out when it falls due. A
  restart cancels what is pending, as the new epoch's first outcomes, and
  a run played to its end cancels what is left. The targets route is the
  local operator's plan, with its checks and messages as before. The
  consumer interface serves the outcome log:
  `GET /consumer/v1/runs/{run_id}/outcomes`.
- `greenhouse-protocol`: the reference gateway acts through any executor
  on its clock (`ClockedExecutor`), names it (`executor_ref`), and takes
  plans again when it is started over after it finished. It knows a run's
  controller targets from its items, as its devices and plants: given
  items without targets, it refuses a `set_target` as acting on what the
  run has not.
- `greenhouse-sim` and the viewer: the builder's zones and fixtures placed
  one by one (P12.3). The simulator's item edits take service zones,
  keep-out volumes, walkways, boxes, cylinders, pipes, pipe runs, rails and
  trays as they take equipment and sensors: placed several at a step,
  copied, spaced, given a value for a field and removed, `place_items`
  taking any of them. A zone or a walkway lies on the floor, so a step
  moves it along the floor only; a new fixture is named apart from the
  pipes or tubes a pipe run or a rail names after itself. The builder's
  palette places each of them, its list shows them, and its inspector
  shows their fields, the ends of a zone's area among them (it follows a
  model two objects deep, leaving out a rotation's quaternion). A pipe or
  a tube clicked in the view chooses its run or its rail.
- viewer and `greenhouse-sim`: the builder's inspector (P12.3). Every
  field of the item chosen, a nested one by its path, and the house's
  envelope and rows, read from the schema the simulator publishes, each
  value changed one edit the simulator makes and checks, undone in one
  step: an item's by `set_field`, the house's by the new `set_value` edit,
  which sets any field of an installation by its path (a list's item by
  its place, `envelope.openings.0.opening`). An item clicked in the view
  is chosen, the one chosen is drawn selected, and the items an error
  names are outlined on the house.
- `greenhouse-sim`: a run carries out a plan (P13.2, decision 0046).
  `RunRequest.plan` holds the protocol's `set_level` and `set_target`
  actions, each at a moment of the run or every day. The address's
  `&schedule=`, `&daily=` and `&targets=` are read into it as written,
  and the run checks it as before. Where a run starts from (`&set=`,
  `&open=`) stays the request's, beside its plan. Every run id, replay
  digest and kept opening day is unchanged. Checkpoints are written in
  format 4, which keeps the run's plan. Formats 3 and 2 are read as it,
  the kept opening days among them; an uploaded checkpoint's plan is
  refused, by the field at fault, if it breaks the protocol's rules. A
  checkpoint's identifier, a digest of its content, changes with the
  format, the kept opening days' too. Its summary is unchanged.
- viewer: the builder's equipment, sensors, doors and vents (P12.3). They
  are listed with their kind and place, and chosen many at once to be
  copied at a step, spaced evenly, given one value for a field, or
  removed. A palette places fans, heaters, dehumidifiers and sensors
  several at a step, and doors and vents on the walls or roof slopes
  chosen, at a step or spread evenly along each, the surfaces read from
  the house the simulator draws. Each is one edit the simulator makes
  (`POST /api/builder/edit`) and is undone in one step; an edit answered
  once the draft has changed is dropped, so that no edit is lost.
- `greenhouse-sim` and the viewer: `POST /api/builder/edit` makes an edit
  of many items (P12.3) on an installation's file, the body's `file`, and
  answers the installation it makes, assessed. The edit, the body's
  `edit`, is one of `builder.items`'s, told apart by its `edit`
  (`place_items`, `repeat_items`, `space_items`, `place_openings`,
  `spread_openings`, `repeat_openings`, `space_openings`, `set_field`,
  `remove_items`), and its JSON Schema is published as
  `builder/edit.schema.json`, from which the viewer's types are generated.
  A body that is no edit is refused by its fields, and an edit the
  installation refuses with the reason.
- `greenhouse-sim`: equipment, sensors, doors and vents edited many at a
  time (P12.3, `builder.items`). Pieces of equipment or sensors are placed
  several at a step, copied, or spaced evenly along an axis; doors and
  vents are placed at a step or spread evenly along each surface chosen,
  such as a row of vents along each roof slope, copied and spaced; one
  field, nested ones by their path, is changed over the items chosen; and
  items are removed. Each edit checks everything it changes, and the
  installation it makes as a file of it is read, before changing
  anything, and names new items after what they copy, with the lowest
  numbers free. An installation's assessment finds a heater or a
  dehumidifier through another or through a row's supports
  (`items_collide`), by the boxes themselves rather than the boxes around
  them, testing only pairs whose boxes along the house's axes meet, and
  doors or vents overlapping on a surface (`openings_overlap`). An
  installation whose layout names an item as a door or vent is named is
  refused.
- `greenhouse-sim`: the local API's routes are a module for each area of
  what it answers (`greenhouse_sim.api.routes`: `system`, `scenarios`,
  `runs`, `checkpoints`, `playback`, `live`, `lab` and `builder`), each
  with the table of its routes at its top, and what they share apart
  (AUDIT.17). `respond`, `live_stream` and `control` are imported as
  before, and every route answers as it did.
- `greenhouse-sim` and the viewer: a scenario's house as the builder's
  start (P12.2). `GET /api/scenarios/{id}/installation` answers a
  scenario's house as an installation, assessed, as its manifest holds it
  with its layout written out (`scenarios.installation.scenario_installation`);
  the builder copies it under an identifier of its own, so that the
  scenario itself is never changed. A scenario planting fewer positions
  than its layout's rows hold is refused, since its copy would plant them
  all; the builder takes only an identifier the simulator does, and says
  why when the scenarios cannot be listed.
- viewer: the setup builder, `/builder` (P12.2). A house is drafted from
  the first form, which reads its fields from the simulator's published
  schema, opened from the drafts or imported from a file; its rows are
  given a crop many at a time, each edit undone and redone in one step,
  by button or Ctrl/⌘+Z, with what stops it running shown as it changes
  and the house drawn as the simulator draws it. A draft is saved revision
  by revision, exported as a file, and a saved revision run as a scenario
  of its own, which the viewer opens. The browser tests' simulator keeps
  its drafts in a file of the run's own.
- `greenhouse-sim`: what the setup builder asks of the API besides its
  drafts (P12.2): `POST /api/builder/basic` makes a first draft from its
  first form's values, `POST /api/builder/assess` reads and assesses an
  installation's file as it is being edited, and `POST /api/builder/scene`
  draws the house it describes, as a scene, to preview it. The first two
  answer with the installation, the format a file of it is written in and
  its findings, so that an editor sends back what it is given; a draft's
  answer is the same, with a `draft` naming the draft and the revision, so
  that one published schema (`services/builder.schema.json`) describes an
  installation once. A form or a file refused, there or as a draft is saved, names
  every field at fault in its answer's `problems`, as the form or the file
  names it: the form checks what the envelope and the rows would refuse,
  such as a ridge below the eaves, before either is made.
- `greenhouse-sim`: the API keeps the installations' drafts and runs them
  (P12.1): `GET /api/drafts`, `GET /api/drafts/{id}` with what stops it
  running, its `revisions`, and `POST` to `save` an installation's file,
  `revert` and `delete`, a change on a stale revision answered `409
  Conflict`. `POST /api/drafts/{id}/run` registers a draft at a revision
  as a scenario of its own, with a period, a site, a seed and a weather,
  which is then listed, drawn and run as any scenario is; a draft with
  errors is refused with each. A draft is answered as the builder answers
  an installation, assessed, with the draft and revision it is under
  `draft`, its schema published once. The server keeps drafts in
  `~/.greenhouse-sim/drafts.sqlite3` unless `--drafts` names another file;
  where that default cannot be made, it starts keeping none.
- `greenhouse-protocol`: one format for acting on a greenhouse (decision
  0046, P13.1), as records, their checks and their published JSON Schemas
  (`greenhouse_protocol/schemas/`). New modules, all additive:
  - `actions`: `Action`, a union by `kind` (`set_level`, `set_target`,
    `water`, `harvest`, `lower`, `remove_leaf`, `inspect`), the protocol's
    own `ActionId`, and `ActionRef` for an occurrence or a fallback;
  - `plan`: `Plan` and `PlannedAction`, with timing (`At`, `Window`,
    `Asap`), `Recurrence`, `Lateness` (`on_late`: run late, skip, critical,
    fallback, abort the plan), `Principal`, `ExecutorRef`, `ActionKey` and
    `ActionState`; a malformed plan (an id twice, a prerequisite missing, a
    cycle, an edge between recurrences that do not pair) is refused whole;
  - `authorisation`: `AuthorisationConfig`, versioned, its groups granting
    action kinds, optionally on targets, delegation and managing plans;
  - `outcome`: `ActionOutcome`, whose fields agree with its status, and its
    typed `ActionEffect`;
  - `assignment`: `Assignment` and `ExecutionReport`, between a gateway and
    an executor;
  - `run`: `RunEpoch`; the consumer interface's `RunDescriptor` gains
    `continues_from`, left out of its JSON when unset.

  Deprecated, unchanged until the simulator carries the new format out:
  `greenhouse_protocol.action` (`RequestedAction`, `ActionResult` and the
  four request types) becomes `actions.Action` in a `plan.Plan`; the
  `ActionOutcome` and `ExecutionStatus` of `execution` become
  `outcome.ActionOutcome` and `OutcomeStatus`; `ActionExecutionAdapter`
  becomes a run's gateway and its executors (P13.1's contracts).
  `MAX_WATER_AMOUNT_ML` moves to `actions`, and `action` re-exports it.
- `greenhouse-protocol`: the contracts for acting on a greenhouse (decision
  0046, P13.1): `contracts.gateway.RunGateway`, a run's gateway, with its
  `/actuation/v1` routes, `Receipt`, `PlanState`, `GatewayLimits` and
  `occurrences`/`check_limits`; `contracts.execution.ActionExecutor`, with
  `Revocation` and `AssignmentStatus`; the consumer interface's outcome log
  (`OutcomeBatch` at `/consumer/v1/runs/{run_id}/outcomes`), held by
  `check_batch` and `check_polls` with `check_outcomes`, one outcome for
  each action however the log is paged. `check_gateway` and
  `check_executor` (with an action of a kind the executor carries out)
  hold an implementation to the contracts' rules, and
  `contracts.memory_gateway` is an in-memory reference implementation of
  both, which passes them, with faults to inject. The schemas of the
  receipt, plan state, limits and outcome batch are published beside the
  records'.

- `greenhouse-sim`: drafts of installations and their revisions are kept
  locally (P12.1, decision 0051): `greenhouse_sim.builder.drafts.DraftStore`
  keeps them in one SQLite file, each revision its installation's file. A
  draft is saved revision by revision, reopened at any, reverted to an
  earlier one (saved again as the latest) and deleted. A change names the
  revision it was made on and is refused if another was saved since, as by
  another window of the editor.
- `greenhouse-sim`: a scenario's manifest holds its house as an
  installation (P12.1, decision 0050). Manifest format 4 writes its
  envelope, its layout's name and the crop each row grows under
  `installation`, in place of format 3's `envelope`, `layout`, `rows`,
  `columns`, `crop_model` and `variety`; its rows and columns are its
  layout's crop rows and their planting positions. A format 3 manifest is
  migrated to it, and refused if its rows and columns are not its layout's.
  A manifest holding an installation a run cannot grow, with a row without
  a crop or rows of different crops, is refused saying so. The model is
  `greenhouse_sim.scenarios.installation.Installation`, which the builder
  imports (its `InstallationDraft` before), and an installation's file in
  format 3 or 4 is read. The packaged manifests are written in format 4:
  every run id and replay digest is unchanged. Each manifest's version, the
  digest of its content, is new, so a checkpoint saved before is refused as
  one of another version of its scenario, and the reference greenhouse's
  kept opening day was written again, changed in that digest alone.
- `greenhouse-sim`: each simulator keeps what it keeps, its climate runs,
  crops, sunlight, checkpoints and kept states, in stores of its own, made
  with it and forgotten with it (`Simulator.forget`, decision 0048): no
  store, lock or thread is made as a module is imported, and a test
  holds that. `stores.forget_everything` is gone. A scenario registered
  with a simulator now runs there as a packaged one does.
- `greenhouse-sim`: a scenario is looked up in the catalogue of the
  simulator answering (decision 0048): the services that look scenarios up
  take it, and a scenario registered with one simulator is listed and run
  by that one alone. Versions, opening days and layouts come from the
  catalogue's entries rather than from the manifests' files.
  `SCENARIO_REGISTRY` is read-only now, the packaged scenarios as
  `catalogue.PACKAGED` holds them.
- `greenhouse-sim`: `greenhouse_sim.builder`, the setup builder's first step
  (P12.0, decision 0050). An installation, the house part of a scenario
  (its envelope, its layout and the crop each row grows), is drafted from a
  form's values, assessed for what stops it running (each finding naming
  the items and rows it concerns), given a crop over many rows at once, and
  exchanged as a file in the manifests' format version, with its JSON
  Schema, `builder/installation.schema.json`. A refused file names each
  field at fault. Nothing in the packaged scenarios changes.
- `greenhouse-sim`: a layout's crop rows are bounded, as an envelope's spans
  and bays are: at most 1,000 rows, 10,000 positions a row and 100,000
  positions in all, and a run of pipes at most 1,000 pipes, so that a small
  file cannot ask for a crop too large to lay out. A row's support shorter
  than its two end legs stands on one leg, at its middle, where laying it
  out divided by zero.
- `greenhouse-sim`: every service that reads or keeps runs takes the
  simulator it keeps them in, and reaches its climate runs, crops,
  sunlight, checkpoints and kept states through it; so does a playback,
  which works its days out in its simulator's (decision 0048). The stores
  are still the services' modules', every simulator's, until each
  simulator makes its own.
- `greenhouse-sim`: the runs played back and the cursors given to
  consumers are a simulator's own (decision 0048): the API's server makes
  its simulator, answers every request from it and closes it as it closes.
  A playback stopped leaves the day it is working out at its next moment,
  rather than finishing the day, so the API stopped with a run playing
  back exits at once rather than after the day (some ten seconds for the
  reference greenhouse).
- Viewer: rows keep their place while a run plays: the climate run's
  loading line keeps its slot, and the View panel's Simulator row one line
  (#301). A checkpoint is uploaded by a button of the viewer's own, in its
  words whatever the browser's language (#303). Each side's panels fold to
  a stripe at the view's edge, kept folded in this browser, and the info
  panel's column is as wide as its widest panel (#304). The info panel's
  sections sit in titled cards by topic: Simulation, House, Equipment,
  Outside (#306).
- `greenhouse-sim`: an envelope may name the gutter lines that keep a post
  on its inner frames (`inner_posts`). A lattice girder under the gutters
  then carries the gutters between, from post to post, drawn and shading
  the sun like the other members. The reference greenhouse's posts inside
  the house now stand at the side walls only, and the tomato compartment's
  leave its middle path, so that no post stands on a pipe rail between the
  rows (#302). Both scenarios' runs have new identities, and the reference
  greenhouse's kept opening day, replay and QA views were worked out again.
  Every other scenario and its runs are unchanged.
- Viewer and `greenhouse-sim`: moves applied to equipment keep the run's
  heating target changes. A playback started over with another layout
  keeps them, each at its moment, and lists them in its state; the viewer
  keeps `&targets=` in the address, followed or not. A restart with the
  layout it plays drops them as before (decision 0049). The Move panel
  says in a line what applying the moves does, the details folded under
  "How moving works", and "Start a new run with these moves" asks first,
  in the panel: "Start the new run" applies them, "Back to the moves" or
  Escape returns to them (#305).
- `greenhouse-sim`: the packaged scenarios are read once into an
  unchanging catalogue (`scenarios.catalogue.PACKAGED`), each with its
  manifest's digest, opening day and layouts; a catalogue of one's own
  (`Catalogue`) registers other scenarios beside them, never in their
  place. `SCENARIO_REGISTRY` holds the packaged scenarios as before. The
  first step of one `Simulator` object owning the simulator's state
  (decision 0048, AUDIT.15).
- `greenhouse-sim`: the services log, at INFO, each run and value they
  make (with how long it took and how many kept ones it was made from),
  keep, take over from a checkpoint's kept states, and let go (past their
  bound, dropped, or forgotten), each named by its scenario and a digest of
  what tells it apart (AUDIT.14). As a library the package prints nothing
  until an application configures logging; the local API does, at INFO for
  the simulator, beside each request's line.
- Releases: a release is a pull request from a `build/release-<version>`
  branch that the repository's owner merges, opened by the owner or a
  release manager listed in `.github/release-managers`. The owner then tags
  its merge commit with `uv run release tag <pull request>`, and the tag's
  push runs the `Release` workflow, which publishes the GitHub release with
  the changelog's section (decision 0045). Both check the release first.
  `uv run release prepare <version>` moves the three packages, the
  protocol's range and the changelog to the version and locks; `uv run
  release video <url>` points the README's demo at an uploaded video. The
  release skill (`.claude/skills/release/SKILL.md`) walks through it.
- `uv run record-demo` cuts the walk-through's recording for the README:
  from the moment the walk-through's opening shot, the house and its crop,
  is drawn, at twice the speed, as an MP4 under GitHub's upload limit, with
  its first frame saved beside it to check. It needs ffmpeg. The
  walk-through lingers 3 s on each caption.
- `greenhouse-sim`: the list of a scenario's fields
  (`GET /api/scenarios/{id}/fields`) is published as a JSON Schema too
  (`services/field_names.schema.json`), the last of the API's answers the
  viewer read by hand (W12). The viewer reads it by its schema, and lists
  no fields from an answer that does not fit, as it did from one it could
  not read. The answer itself is unchanged.

## 0.3.0 - 2026-10-21

The reference greenhouse's run played back against one clock, which the
viewer and a consumer follow (P10), under a season, with a thermostat on
its heater; the consumer interface in the protocol; and the climate
controller's first steps (P11): the controller as data, and heating
targets changed from a moment on, from the viewer or through the
simulator's API. Every run's identity changes, and scenario manifests and
checkpoints are in format 3; manifests in formats 1 and 2, and format 2
checkpoints, are still read.

- The viewer follows a scenario's own run as it is played back (#245):
  its moment moves with the playback's clock, its own play and sliders
  stand aside while it follows (#270), and a "Heating targets" section sets
  the run's heating setpoints from the moment drawn, or the run played
  back's from its next minute (#274). Every group of its info panel folds
  to a line that says how it stands (#273), the controls list each action
  once (#272), and the crop stays drawn under the sun, its geometries
  disposed once nothing draws them (#269).
- `greenhouse-sim`: every answer of the API that the viewer reads is
  published as a JSON Schema beside the service that gives it
  (`greenhouse_sim/services/*.schema.json` and its kin, W12), and the viewer
  reads each answer by its schema, refusing one that does not fit.
- `greenhouse-sim`: the API reads the run a request asks for once, for
  every route that makes or keeps one (W11): the timeline, which ignored
  `&open=` and `&weather=`, now refuses a malformed one as the others do.
- `greenhouse-sim`: a heater gives its heat to the air its outlet blows
  through, along its heading over its jet's core, weighted as a round jet's
  speed is, rather than to the few cells around its body (#261). In the
  reference greenhouse's first minutes its warmest cells were 102 to 108 °C
  and are now 50 to 55 °C, a unit heater's outlet. Its total heat is the
  same, and so is the house's air, which the run follows after its first
  two hours: the reference run's day 0 replay digest changes, and its later
  days and opening days do not. In a shut house the grid's mean now runs
  about half a degree above the whole house's, its heat kept from the cold
  glass.
- `greenhouse-sim`: a run's heating setpoints can change from a moment on
  (#274, decision 0043): `&targets=3600:heating_day:24` on every route that
  makes or keeps a run, its thermostat heating to the targets in force,
  each change part of the run. A playback's run is steered while it plays
  by `POST .../playback/targets?targets=heating_day:24`, from its clock's
  next minute, in the same run and epoch; its state lists the changes. The
  equipment route gives the thermostat's setpoints by day and by night.
  Checkpoints are in format 3, keeping a run's target changes; format 2 is
  read as one that made none, and the opening days are written again in
  format 3. Runs that change no target keep their identity.
- `greenhouse-sim`: scenario manifests are in format 3 (P11.1). A
  scenario's `thermostat` is now the heating loop of its climate
  controller, `control`, which holds its loops, their targets, bands and
  stages, and checks them (`climate.control`): heating, venting in stages,
  circulation and dehumidifying, a dead band kept between heating and
  venting. A scenario runs its heating loop alone until the house decides
  every loop (P11.2); the others are refused until then. Manifests in
  formats 1 and 2 are migrated as they are read. The runs do not change,
  but every run's identity does, since it covers the scenario's whole
  configuration: the reference run's id, and the digests of its manifest
  kept beside its opening days and its replay, are written again.
- `greenhouse-sim`: a playback plays its scenario's own layout or one
  rearranged (#271, decision 0041). `POST .../playback/restart?layout=`
  starts it over with that layout's run from its first day, a new run with
  its own identity and epochs, and `start` takes a layout too; its state
  says the layout it plays. A consumer finds the new run in its list of
  runs. The viewer's Move panel holds moves as a draft: equipment and
  sensors dragged stay where they are dropped, and "Start a new run with
  these moves" applies them all at once from the run's start, starting the
  run played back over with them while the view follows it.
- `greenhouse-sim`: the climate's 3D air takes steps up to 0.9 of the
  longest that keeps each new temperature a weighted mean of the old ones,
  not half of it: a late day of the reference greenhouse draws its air in
  1.3 s, not 2.2, and a day step costs about 4.3 s, not 5.2 (#198). The
  air drawn moves by 0.02 K at most. The sensors read the grid only through
  a run's first two hours, the house's air after: there, a few readings
  move by one step of their rounding (20 of the reference run's 2,341 in
  its first three hours, by 0.1), and none after. The reference QA page's
  kept views are written again.
- `greenhouse-sim`: air past water's boiling point holds any water, and
  none condenses from it. A cell the heater warmed past 100 °C used to lose
  more water than it held, as the saturation ratio's formula turns
  negative there: in the reference greenhouse's first minutes the house's
  humidity cell by cell ran to ±10⁸ %, and its hygrometers, which read the
  grid run through a run's first two hours, read 0% and then 100% for over
  an hour. They now read 43 to 89%. The reference run's day 0 replay digest
  changes with them; days 1 and 2, read from the house's air, do not.
- `greenhouse-sim`: the reference greenhouse's back temperature sensor
  drifts 0.001 °C an hour, not 0.01. Its drift grows from the run's start,
  and over the 120-day season 0.01 added 29 °C, so it read 42 to 58 °C in
  June; now it reads about 2 °C high by the opening day, still a fault a
  consumer can find. The run's identity changes with it.
- `greenhouse-protocol`: the consumer interface
  (`greenhouse_protocol.contracts.consumer`, decision 0040, P10.1): how a
  client reads a running producer, whatever it is. Routes under
  `/consumer/v1` answer a run's identity, epoch and clock, its greenhouse
  description, and its observations and events after a cursor, in delivery
  order, with nothing from after the run's clock. `check_batch` and
  `check_polls` hold a producer to the rules, and a recorded exchange
  (`tests/fixtures/consumer/exchange.json`) lets a client be built before
  any producer serves it.
- `greenhouse-sim`: a scenario's own run played back against one clock
  (decision 0041), which the viewer and a consumer follow: its point
  sensors' readings worked out ahead, day by day, at a consumer's cadence
  of 300 s, and served only as far as the clock has reached; the run's
  identity, epoch and instant said the same way to both. The API starts,
  plays, pauses, restarts and paces it (`/api/scenarios/{id}/playback`).
- `greenhouse-sim`: the consumer interface served from a played-back run
  (P10.4): `GET /consumer/v1/runs`, a run, its greenhouse, and its
  observations and events after a cursor, on the API's loopback server;
  observed records only. Besides the sensors' readings, the run's
  organ-level crop delivers a daily walk through it at noon (each plant's
  fruit and red fruit counted, their mass estimated, its height measured,
  with the scenario's observation errors) and its weekly harvests, one
  `HARVEST` event per plant picked. `uv run api --play reference_greenhouse
  [--hold]` starts the run with the API, held until told to play if asked.
- `greenhouse-sim`: a season and a thermostat (P10.3, decision 0042). A
  scenario's weather can follow the year (`"kind": "seasonal"`): each day's
  coldest and warmest temperatures go from winter's to summer's and wander
  in spells drawn from the seed, each day its own clouds. A thermostat runs
  a heater by the house's air, on below its setpoint by half its band and
  off above it by as much, a setpoint by day and one by night; a command to
  the heater takes it over. The heat a run's heaters give is counted, and
  played back hour by hour as `HEATING_ENERGY_INCREMENT_MJ_M2`, modelled
  heat input per square metre of floor, not a meter's reading. The viewer draws
  and says the thermostat's heater as the run has it
  (`GET /api/scenarios/{id}/climate/equipment`). A run's identity now covers
  everything its scenario is made of, so a changed manifest or layout is
  another run.
- `greenhouse-sim`: the reference greenhouse under a season from 1 March
  and its heater, now 30 kW, on a thermostat at 18 °C by day and 16 °C by
  night, in place of the cold spring day every day and the heater by the
  clock. Its run is another: its identity, its opening day and its numbers
  change.
- `greenhouse-sim`: the identifier of a piece of equipment
  (`actuator_id`), a sensor (`sensor_id`) or a door or vent (`opening_id`)
  holds only letters, digits, `_`, `.` and `-`, as `layout.schema.json` and
  `scenario.schema.json` now say. The API's parameters write identifiers
  between `:` and `,`, so an item named otherwise could not be set,
  scheduled or moved; a layout or scenario that names one is now refused
  as it is read. Scenario manifests are in format 2 for it
  (`schema_version`, decision 0031); a format 1 manifest is read as format
  2, and refused only if it names an item otherwise.

## 0.2.0 - 2026-10-19

The simulator's greenhouse, crop, air, sensors and sun, the reference
scenario's season, and the browser viewer that draws them (P00 to P09).
Several entries break 0.1.0's interfaces: the Python floor, records'
timestamps, a description's tuples, and worlds serialized by 0.1.0.

- All three packages now require Python 3.14 or newer (previously 3.12).
- `greenhouse-protocol`: every record's timestamps are timezone-aware, checked
  as a record is built (`greenhouse_protocol.instant.Instant`): an
  observation, event, frame or greenhouse description with a naive time is
  refused, as a capture already was. An observation's quality is written in
  order, so its bytes do not depend on the process. `check_media` refuses a
  capture that names no greenhouse.
- `greenhouse-protocol`: a greenhouse description, an action and an outcome
  check every edit as they were checked when built, and a refused edit
  leaves them as they were. A description's plants, compartments and layout
  are frozen, and its `plants`, `compartments` and `all_plants`, and a
  compartment's `plants`, are tuples: a plant or compartment is added or
  changed by assigning the description's field, which checks its identity.
- `greenhouse-sim`: the simple tomato model's own values (a plant's growth
  multiplier and water stress; a fruit's target diameter, growth-rate
  multiplier and ripening day) move from `PlantWorld` and `Fruit` to
  `GreenhouseWorld.plant_model`. Worlds serialized by earlier versions no
  longer load.
- `greenhouse-sim`: `ScenarioConfig` refuses values no run can have:
  `rows`, `columns`, `duration_days`, `truss_interval_days`,
  `fruit_growth_days_to_target` and `water_capacity_ml` are positive, and
  `random_seed` and `max_trusses` are not negative. Such values used to be
  accepted, and some then failed deep in a run.
- `greenhouse-sim`: plant, environment and sensor models plug into
  `SimulationEngine` through contracts (`PlantModel`, `EnvironmentModel`,
  `SensorModel`), with the existing dynamics kept as the default simple
  models. The internal modules are regrouped by domain; the public import
  paths are unchanged and now documented.
- `greenhouse-sim`: `scene_snapshot` describes a world as a renderable scene,
  in metres with z up.
- `greenhouse-sim`: a local API for the browser viewer
  (`python -m greenhouse_sim.api`), using only the standard library. It
  refuses a body over 64 MB, one that does not arrive in full, or one
  holding `NaN` or `Infinity`, and answers `PUT`, `PATCH` and `DELETE`
  with 405.
- A browser viewer for the simulator in `greenhouse_sim/web`, outside the
  Python package.
- `greenhouse-sim`: a greenhouse as data (P01, P02): its envelope, spans and
  bays, glazing, doors and vents, and its layout of rows, gutters, rails,
  benches, equipment and sensors, read from JSON files and checked.
- `greenhouse-sim`: an organ-level tomato model (P03): stochastic
  development, procedural plant geometry, crop work (pruning, harvesting,
  lowering) and a plant lab.
- `greenhouse-sim`: the greenhouse's air (P04, P05, P07): environment fields
  on a grid, prescribed airflow and OpenFOAM's out of process, and a climate
  driven by fans, a heater, a dehumidifier and vents, under recorded,
  synthetic or constant weather, with the house's air as one volume through
  a run.
- `greenhouse-sim`: virtual sensors and cameras (P06), sampling at most
  once a second, with noise, bias, drift, latency and dropouts, an
  observation log and each sensor's freshness; and the sun (P08): its
  position, the glazing's transmission, shadows, and each plant's light.
- `greenhouse-sim`: the reference scenario and its season (P09): every
  scenario a versioned JSON manifest; the reference greenhouse's 32 plants
  grown organ by organ through 120 days in their run's air and their own
  light, on one clock, with a timeline; checkpoints, of which an upload
  is refused unless a run could reach it, branches and replay digests; a
  kept opening day; a QA mode with the truth and a developer panel; golden
  views; a benchmark (`python -m greenhouse_sim.benchmark`); and the
  API's `Server-Timing` header.
- The viewer draws all of it (P00 to P09), with screenshot regression in a
  pinned container, and `uv run demo` starts the API and the viewer
  together and opens the reference greenhouse (`docs/demo.md`).
- The viewer zooms towards the point under the pointer and stops at the
  camera's closest approach, hides the overlays over the scene apart from
  the run, folds a run's daily schedule to a summary, and gives up the
  requests it no longer needs.
- A clone is a uv workspace: `uv run <command>` installs Python 3.14 and
  the packages and runs a task, `uv run setup` installs the viewer's
  packages, Chromium and the git hooks, and `uv run help` lists the rest
  (`demo`, `start`, `api`, `viewer`, `check`, `viewer-checks`,
  `browser-tests`, `record-demo`; decision 0039).
- `greenhouse-adapters`: a verified artifact is hashed again once its size,
  inode or modification time changes, and after every fetch; a fetched
  file that fails its checksum is moved aside, so the next run fetches it
  again. A download the publisher answers with 429 or 5xx, or that the
  connection cuts short, is resumed up to four times, waiting longer each
  time, and its bytes are kept; a resume no longer empties the partial
  file on an error, and a short or long body never reaches the final path.
- `greenhouse-adapters`: `greenhouse-data` ends a checksum mismatch, a
  network error or an archive that is not one in a line and exit code 1,
  instead of a traceback.
- `greenhouse-adapters`: a canonical build writes only records that pass
  the protocol's checks, and otherwise raises `RefusedBuild`, naming the
  first violations. It dates a greenhouse by its first reading rather than
  by when the build ran, and refuses a source with no readings.
- `greenhouse-adapters`: `excel_serial_to_utc` refuses a local time that
  the clocks skip or repeat, as `matlab_datenum_to_utc` already did.
- `greenhouse-adapters`: an artifact's name is a plain file name, with no
  folder, `..` or `:`; manifests and the canonical tier are read and
  written as UTF-8; and `greenhouse-data inventory --write` refuses to
  overwrite an installed package's manifests.
- All three packages now require pydantic 2.12.2 or newer (previously 2.9):
  `Observation` leaves its unset fields out with `exclude_if`, which
  pydantic 2.11 ignores, and 2.12.0 fails on Python 3.14. CI installs the
  protocol and the adapters at their lowest dependencies and tests them.

## 0.1.0 - 2026-09-24

First public release.

- `greenhouse-protocol`: canonical records, record store and query
  contracts with an inclusive `up_to` boundary, the action-execution
  contract, conformance checks, and an in-memory reference store.
- `greenhouse-sim`: deterministic simulator with a hidden world, noisy
  sensors, semantic actions through a pluggable executor, three scenarios,
  and ground truth behind an evaluation-only interface.
- `greenhouse-adapters`: dataset manifests, checksummed and resumable
  artifact resolution with download caps per profile, the deterministic
  canonical tier, adapters for the WUR Autonomous Greenhouse Challenge 2023
  pre-trial and 2024 challenge datasets, and the `greenhouse-data` command.
