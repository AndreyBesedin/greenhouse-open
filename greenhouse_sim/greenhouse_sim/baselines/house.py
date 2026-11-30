"""The house as a baseline knows it from its context (P25.5, decision
0081): its sensors of a quantity and the latest reading of each, and the
devices its principal's grants let it set, each by what it does.

A baseline names its sensors and devices from its context, never by hand;
a device that opens may be a door, which a benchmark that keeps its doors
shut leaves out of its grants.
"""

from collections.abc import Iterable, Mapping, Sequence

from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.authorisation import Grant
from greenhouse_protocol.context import CapabilityContext, DeviceControl, SourceKind
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.observation import Observation


def sensors_of(context: CapabilityContext, observed: ObservationType) -> frozenset[str]:
    """The house's sensors of one quantity, by their ids: those that
    observe it, an outside one's being a type of its own."""
    return frozenset(
        source.source_id
        for source in context.sources
        if source.kind == SourceKind.SENSOR
        and any(quantity.observation_type == observed for quantity in source.quantities)
    )


def may_set(grants: Iterable[Grant], device_id: str) -> bool:
    """Whether a principal with `grants` may set a device's level."""
    return any(grant.allows(SetLevel(device_id=device_id, level=0.0)) for grant in grants)


def devices_by_role(
    context: CapabilityContext, roles: Sequence[str]
) -> dict[str, tuple[DeviceControl, str]]:
    """The devices the context's grants let its principal set, by id, each
    with the first of `roles` it does; one that does none of them is left
    out."""
    found = {}
    for device in context.devices:
        role = next((role for role in roles if role in device.does), None)
        if role is not None and may_set(context.grants, device.device_id):
            found[device.device_id] = (device, role)
    return found


class LatestReadings:
    """The latest reading of each of a baseline's sensors, by quantity: by
    when it was taken, whatever order the readings were delivered in, and
    kept until a newer one comes. A reading of another sensor, or of
    another quantity, is not kept."""

    def __init__(self, sensors: Mapping[ObservationType, frozenset[str]]) -> None:
        self._sensors = dict(sensors)
        self._latest: dict[ObservationType, dict[str, Observation]] = {
            observed: {} for observed in self._sensors
        }

    def read(self, observations: Iterable[Observation]) -> None:
        for reading in observations:
            sensor = reading.sensor_id
            kept = self._latest.get(reading.observation_type)
            if (
                sensor is None
                or kept is None
                or sensor not in self._sensors[reading.observation_type]
            ):
                continue
            last = kept.get(sensor)
            if last is None or reading.timestamp >= last.timestamp:
                kept[sensor] = reading

    def mean(self, observed: ObservationType) -> float | None:
        """The mean of the latest reading of each sensor of one quantity;
        none if none has read yet."""
        values = [reading.value for reading in self._latest[observed].values()]
        return sum(values) / len(values) if values else None
