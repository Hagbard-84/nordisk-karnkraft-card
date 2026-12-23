from homeassistant.config_entries import ConfigFlow

from .const import DOMAIN
from .coordinator import async_fetch


class KarnkraftConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        errors = {}
        if user_input is not None:
            try:
                await async_fetch(self.hass)
            except Exception:
                errors["base"] = "cannot_connect"
            else:
                return self.async_create_entry(title="Nordisk kärnkraft", data={})
        return self.async_show_form(step_id="user", errors=errors)
