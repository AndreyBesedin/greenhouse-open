"""A baseline's provenance (P25.5, decision 0081): where its rules come
from, how far it departs from them, and what it could see.

A baseline is a policy like any other, made from its entry by its factory
and reading only its port. Beside its code, a file read through
`BaselineProvenance` names:

- **its name and version,** those of the policy's identity, which every
  episode's record names, and the factory an experiment makes it with;
- **its source** (`BaselineSource`): the publication or dataset, its DOI
  or address, its licence, its version or commit, and the file or section
  its rules come from; for a rule of the repository's own, the repository
  and the module that holds it;
- **its fidelity** (`Fidelity`): *exact*, *adapted* with each departure
  listed, a *proxy*, or an *own rule*;
- **its information** (`benchmark.Information`): *matched*, *privileged*
  or *oracle*;
- **its parameters,** each with its value, unit and source;
- **what it reads,** by observation type, and **the actions it gives,** by
  kind and by what the devices it acts on do, as a context names it;
- **its reference test,** by its pytest node id: the test that holds it to
  its source on inputs worked out apart from it.

Its version moves when its parameters or its rules do, as its identity's
does.
"""

from enum import StrEnum
from typing import Annotated, Final, Literal, Self

from pydantic import BaseModel, ConfigDict, FiniteFloat, StringConstraints, model_validator

from greenhouse_protocol.actions import ActionKind, Identifier
from greenhouse_protocol.benchmark import Information
from greenhouse_protocol.budget import Name
from greenhouse_protocol.enums import ObservationType

# The format of a provenance file, changed when a reader of the last could
# misread it.
PROVENANCE_VERSION: Final = 1
# The source an own rule names: the repository its code is in.
THE_REPOSITORY: Final = "the repository"
# A factory by its import path, as an experiment's entry names it.
type Factory = Annotated[str, StringConstraints(pattern=r"^[A-Za-z_][\w.]*:[A-Za-z_][\w.]*$")]
# A test by its pytest node id: its file from the repository's root, then
# its name, within its class if it has one.
type NodeId = Annotated[str, StringConstraints(pattern=r"^[\w./-]+\.py(::\w+)+$")]


class Fidelity(StrEnum):
    """How faithful a baseline is to its source (decision 0081)."""

    EXACT = "exact"  # its source's rules as they are
    ADAPTED = "adapted"  # its source's rules, with departures, each listed
    PROXY = "proxy"  # it stands for a practice, such as a grower's logged setpoints
    OWN_RULE = "own_rule"  # a rule of the repository's own


class BaselineSource(BaseModel):
    """Where a baseline's rules come from: the publication or dataset, or
    the repository for an own rule; its DOI or address; its licence; its
    version or commit; and the file or section its rules come from, an own
    rule's module."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    citation: Name
    address: Name | None = None
    licence: Name | None = None
    version: Name | None = None
    section: Name


class BaselineParameter(BaseModel):
    """A number a baseline's rules take: its value, its unit, and where the
    value comes from."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    name: Identifier
    value: FiniteFloat
    unit: Name
    source: Name


class ActionGiven(BaseModel):
    """An action a baseline gives: its kind, and the devices it gives it to
    by what they do, as a context names it (`heats`, `opens`); none for a
    kind that acts on no device."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: ActionKind
    does: Name | None = None


class BaselineProvenance(BaseModel):
    """A baseline's provenance, as its file holds it: see the module.
    Refused when its departures are listed and it is not adapted, or not
    listed and it is; when an own rule names a source other than the
    repository, or a source from outside the repository gives no address
    or licence; and when it names a parameter, a reading or an action
    twice."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    provenance_version: Literal[1] = PROVENANCE_VERSION
    name: Identifier
    version: Name
    factory: Factory
    description: Name
    source: BaselineSource
    fidelity: Fidelity
    departures: tuple[Name, ...] = ()
    information: Information
    parameters: tuple[BaselineParameter, ...] = ()
    reads: tuple[ObservationType, ...] = ()
    gives: tuple[ActionGiven, ...] = ()
    reference_test: NodeId

    @model_validator(mode="after")
    def _departures_of_an_adaptation(self) -> Self:
        if (self.fidelity == Fidelity.ADAPTED) != bool(self.departures):
            raise ValueError(f"baseline {self.name!r} lists its departures exactly when adapted")
        return self

    @model_validator(mode="after")
    def _its_source_named(self) -> Self:
        own = self.fidelity == Fidelity.OWN_RULE
        if own != (self.source.citation == THE_REPOSITORY):
            raise ValueError(
                f"baseline {self.name!r}'s source is {THE_REPOSITORY} exactly when it is an own"
                " rule"
            )
        if not own and (self.source.address is None or self.source.licence is None):
            raise ValueError(
                f"baseline {self.name!r} comes from outside the repository: its source gives its"
                " address and licence"
            )
        return self

    @model_validator(mode="after")
    def _each_named_once(self) -> Self:
        named: tuple[tuple[str, list[str]], ...] = (
            ("parameters", [parameter.name for parameter in self.parameters]),
            ("readings", [str(observed) for observed in self.reads]),
            ("actions", [f"{given.kind} on what {given.does}" for given in self.gives]),
        )
        for kind, names in named:
            repeated = sorted({name for name in names if names.count(name) > 1})
            if repeated:
                raise ValueError(f"baseline {self.name!r} names {kind} more than once: {repeated}")
        return self
