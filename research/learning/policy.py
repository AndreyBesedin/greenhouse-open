"""A learned climate policy (the research priorities' next experiments,
item 4): a small network, trained elsewhere (`research.learning.train`),
run as any policy is, on what its sensors read and the clock.

Its settings name a file of networks, one for each training seed, by its
path and its SHA-256, and its cadence. Its seed, an experiment's trial,
picks the network its training seed gave: each trial is one training
seed's policy. The file is refused unless its digest is the one its
settings give, so that a run names the networks it ran with, as its record
does (`files`), and no other. The networks read and set what
`research.learning.features` gives, at the version they were trained at;
each is a stack of dense layers, `tanh` between them, its last layer's
outputs held to [−1, 1]. It draws nothing at a decision: the same readings
give the same levels.

It imports nothing but NumPy beyond the repository's packages, so that it
runs without the libraries that trained it.
"""

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Annotated, Final

import numpy as np
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, PolicyIdentity
from numpy.typing import NDArray
from pydantic import BaseModel, ConfigDict, Field, JsonValue

from research.learning.features import FEATURES_VERSION, INPUTS, OUTPUTS, Levels, Readings

NETWORKS_VERSION: Final = 1
ACTIVATION: Final = "tanh"
SHA256: Final = r"^[0-9a-f]{64}$"
# How often it decides, by default: five minutes.
DECIDE_EVERY_S: Final = 300.0
# How often a sensor reads, as the benchmark gives it: each reading stands
# for this long in what is counted.
READINGS_EVERY_S: Final = 60.0


class Layer(BaseModel):
    """A dense layer: `weight` by output, then input, and `bias`."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    weight: tuple[tuple[float, ...], ...]
    bias: tuple[float, ...]


class Networks(BaseModel):
    """A file of networks: one for each training seed, by the seed."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    networks_version: int
    features_version: int
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]
    activation: str
    networks: dict[str, tuple[Layer, ...]]

    def checked(self) -> Networks:
        """Itself, refused unless it reads and sets what this code gives,
        and each network's layers chain from the inputs to the outputs."""
        if self.networks_version != NETWORKS_VERSION:
            raise ValueError(f"networks at version {self.networks_version}, not {NETWORKS_VERSION}")
        if self.features_version != FEATURES_VERSION:
            raise ValueError(
                f"networks trained on features version {self.features_version},"
                f" not {FEATURES_VERSION}"
            )
        if self.inputs != INPUTS or self.outputs != OUTPUTS:
            raise ValueError("the networks read or set other than this policy's features")
        if self.activation != ACTIVATION:
            raise ValueError(f"the networks' activation is {self.activation!r}, not {ACTIVATION!r}")
        for seed, layers in self.networks.items():
            width = len(INPUTS)
            for layer in layers:
                if any(len(row) != width for row in layer.weight) or len(layer.bias) != len(
                    layer.weight
                ):
                    raise ValueError(f"network {seed}'s layers do not chain")
                width = len(layer.weight)
            if not layers or width != len(OUTPUTS):
                raise ValueError(f"network {seed} gives {width} outputs, not {len(OUTPUTS)}")
        return self


class LearnedPolicySettings(BaseModel):
    """Its settings: see the module."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    networks: Annotated[str, Field(min_length=1)]
    networks_sha256: Annotated[str, Field(pattern=SHA256)]
    decide_every_s: Annotated[float, Field(gt=0.0)] = DECIDE_EVERY_S


def read_networks(path: Path, sha256: str) -> Networks:
    """The networks at `path`, refused unless the file's SHA-256 is
    `sha256`."""
    given = path.read_bytes()
    found = hashlib.sha256(given).hexdigest()
    if found != sha256:
        raise ValueError(f"{path}'s SHA-256 is {found}, not the {sha256} its settings give")
    return Networks.model_validate_json(given).checked()


class Network:
    """One network, run: its outputs from its inputs."""

    def __init__(self, layers: tuple[Layer, ...]) -> None:
        self._layers = [
            (np.asarray(layer.weight, dtype=np.float64), np.asarray(layer.bias, dtype=np.float64))
            for layer in layers
        ]

    def outputs(self, inputs: NDArray[np.float64]) -> NDArray[np.float64]:
        hidden = inputs
        for at, (weight, bias) in enumerate(self._layers):
            hidden = weight @ hidden + bias
            if at < len(self._layers) - 1:
                hidden = np.tanh(hidden)
        return np.clip(hidden, -1.0, 1.0)


class LearnedPolicy:
    """The policy, its network picked by its seed: see the module. Refused
    with settings its settings' model refuses, a file whose digest is not
    its settings', no seed, or a seed the file has no network for."""

    identity: Final = PolicyIdentity(name="learned_climate_policy", version="1")

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        self.settings = LearnedPolicySettings.model_validate(settings)
        if seed is None:
            raise ValueError("a learned policy's seed picks its training seed's network: give one")
        networks = read_networks(Path(self.settings.networks), self.settings.networks_sha256)
        layers = networks.networks.get(str(seed))
        if layers is None:
            raise ValueError(f"the networks hold none for seed {seed}: {sorted(networks.networks)}")
        self._network = Network(layers)

    @property
    def decide_every_s(self) -> float:
        return self.settings.decide_every_s

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._readings = Readings(context, READINGS_EVERY_S)
        self._levels = Levels(context)

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        self._readings.read(at, delivered.observations)
        inputs = self._readings.inputs(self._levels.levels)
        return self._levels.decide(self._network.outputs(inputs).tolist())

    def stop(self) -> None:
        pass


def networks_json(networks: dict[str, list[tuple[list[list[float]], list[float]]]]) -> str:
    """A file of networks, by training seed, each its layers' weights and
    biases, as `LearnedPolicy` reads it."""
    made = Networks(
        networks_version=NETWORKS_VERSION,
        features_version=FEATURES_VERSION,
        inputs=INPUTS,
        outputs=OUTPUTS,
        activation=ACTIVATION,
        networks={
            seed: tuple(
                Layer(weight=tuple(tuple(row) for row in weight), bias=tuple(bias))
                for weight, bias in layers
            )
            for seed, layers in networks.items()
        },
    ).checked()
    return json.dumps(made.model_dump(mode="json"), indent=None, separators=(",", ":")) + "\n"
