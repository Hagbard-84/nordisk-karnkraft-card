from datetime import timedelta

DOMAIN = "nordisk_karnkraft"
VERSION = "0.3.0"
API_URL = "https://www.nordiskkarnkraft.se/api/v1/reactors"
USER_AGENT = "HomeAssistant-NordiskKarnkraft/0.3.0"
UPDATE_INTERVAL = timedelta(minutes=5)
ATTRIBUTION = "Data: Nordisk kärnkraft, https://www.nordiskkarnkraft.se (CC BY 4.0)"
CARD_URL = "/nordisk_karnkraft/nordisk-karnkraft-card.js"
NAMES = ["Oskarshamn 3", "Ringhals 3", "Ringhals 4", "Forsmark 1", "Forsmark 2", "Forsmark 3"]
STATUSES = {
    "operational": "I drift",
    "reduced": "Reducerad effekt",
    "rampingUp": "Startar upp",
    "rampingDown": "Sänker effekt",
    "maintenance": "Underhåll",
    "failure": "Fel",
    "unknown": "Orsak okänd",
}
