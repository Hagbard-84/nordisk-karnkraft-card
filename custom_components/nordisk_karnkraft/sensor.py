from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.const import UnitOfPower
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import ATTRIBUTION, DOMAIN, NAMES


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = entry.runtime_data
    entities = [cls(coordinator, name) for name in NAMES for cls in (PowerSensor, StatusSensor)]
    entities.append(TotalSensor(coordinator))
    async_add_entities(entities)


def _slug(name):
    return name.lower().replace(" ", "_")


def _device(key, name):
    return DeviceInfo(
        identifiers={(DOMAIN, key)},
        name=name,
        manufacturer="Nordisk kärnkraft",
        entry_type=DeviceEntryType.SERVICE,
    )


class ReactorEntity(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    _attr_attribution = ATTRIBUTION
    _attr_icon = "mdi:atom"
    suffix = ""

    def __init__(self, coordinator, name):
        super().__init__(coordinator)
        self.reactor = name
        slug = _slug(name)
        self._attr_unique_id = f"{slug}_{self.suffix}"
        self._attr_device_info = _device(slug, name)
        self.entity_id = f"sensor.{slug}_{self.suffix}"

    @property
    def available(self):
        return super().available and self.reactor in self.coordinator.data


class PowerSensor(ReactorEntity):
    suffix = "effekt"
    _attr_name = "Effekt"
    _attr_device_class = SensorDeviceClass.POWER
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_native_unit_of_measurement = UnitOfPower.MEGA_WATT

    @property
    def native_value(self):
        return self.coordinator.data[self.reactor]["power"]

    @property
    def extra_state_attributes(self):
        r = self.coordinator.data.get(self.reactor)
        if not r:
            return None
        pct = round(100 * (r["power"] or 0) / r["max"]) if r["max"] else 0
        return {"max": r["max"], "utilization": pct, "status": r["status"]}


class StatusSensor(ReactorEntity):
    suffix = "status"
    _attr_name = "Status"

    @property
    def native_value(self):
        return self.coordinator.data[self.reactor]["status"]


class TotalSensor(CoordinatorEntity, SensorEntity):
    _attr_has_entity_name = True
    _attr_attribution = ATTRIBUTION
    _attr_name = "Total effekt"
    _attr_unique_id = "total_effekt"
    _attr_device_class = SensorDeviceClass.POWER
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_native_unit_of_measurement = UnitOfPower.MEGA_WATT

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_device_info = _device("total", "Svensk kärnkraft")
        self.entity_id = "sensor.svensk_karnkraft_total_effekt"

    @property
    def native_value(self):
        return sum(r["power"] or 0 for r in self.coordinator.data.values())

    @property
    def extra_state_attributes(self):
        cap = sum(r["max"] or 0 for r in self.coordinator.data.values())
        return {
            "capacity": cap,
            "utilization": round(100 * self.native_value / cap) if cap else 0,
            "reactors_found": len(self.coordinator.data),
        }
