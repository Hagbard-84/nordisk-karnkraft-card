import logging

from aiohttp import ClientTimeout

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import API_URL, DOMAIN, NAMES, STATUSES, UPDATE_INTERVAL, USER_AGENT

_LOGGER = logging.getLogger(__name__)


async def async_fetch(hass: HomeAssistant) -> dict:
    """Hämta de svenska reaktorerna, med namnet som nyckel."""
    session = async_get_clientsession(hass)
    async with session.get(
        API_URL,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
        timeout=ClientTimeout(total=30),
    ) as response:
        response.raise_for_status()
        data = await response.json()

    reactors = {
        r["name"]: {
            "status": STATUSES.get(r["status"], r["status"]),
            "power": r["power"],
            "max": r["maxPower"],
        }
        for r in data["reactors"].values()
        if r["country"] == "se" and r["name"] in NAMES
    }
    if not reactors:
        raise ValueError("Inga svenska reaktorer i svaret")
    return reactors


class KarnkraftCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, entry) -> None:
        super().__init__(
            hass, _LOGGER, config_entry=entry, name=DOMAIN, update_interval=UPDATE_INTERVAL
        )

    async def _async_update_data(self) -> dict:
        try:
            return await async_fetch(self.hass)
        except Exception as err:
            raise UpdateFailed(f"Kunde inte hämta reaktordata: {err}") from err
