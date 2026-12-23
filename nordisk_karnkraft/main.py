#!/usr/bin/env python3
"""Hämtar reaktordata från nordiskkarnkraft.se och publicerar den som sensorer i Home Assistant.

Copyright (c) 2026 Hagbard. MIT-licens (se LICENSE).
Fristående och inofficiellt: ingen koppling eller samarbete med nordiskkarnkraft.se.
"""
import json
import os
import shutil
import time
import urllib.request

OPTIONS = json.load(open("/data/options.json"))
URL = "https://www.nordiskkarnkraft.se/api/v1/reactors"
# Datan uppdateras var 5:e minut, så tätare hämtningar ger inget nytt.
INTERVAL = max(5, int(OPTIONS.get("interval_minutes", 5))) * 60
TOKEN = os.environ.get("SUPERVISOR_TOKEN", "")
API = "http://supervisor/core/api"
UA = "HomeAssistant-NordiskKarnkraft-addon/0.2 (hobbyprojekt, hämtar sällan)"
ATTRIBUTION = "Data: Nordisk kärnkraft, https://www.nordiskkarnkraft.se (CC BY 4.0)"

NAMES = ["Oskarshamn 3", "Ringhals 3", "Ringhals 4", "Forsmark 1", "Forsmark 2", "Forsmark 3"]
# Samma ord som sidan visar för varje statuskod i API:et.
STATUSES = {
    "operational": "I drift",
    "reduced": "Reducerad effekt",
    "rampingUp": "Startar upp",
    "rampingDown": "Sänker effekt",
    "maintenance": "Underhåll",
    "failure": "Fel",
    "unknown": "Orsak okänd",
}


def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def fetch():
    req = urllib.request.Request(URL, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def parse(data):
    found = {
        r["name"]: {
            "name": r["name"],
            "status": STATUSES.get(r["status"], r["status"]),
            "power": r["power"],
            "max": r["maxPower"],
        }
        for r in data["reactors"].values()
        if r["country"] == "se"
    }
    return [found[n] for n in NAMES if n in found]


def slug(name):
    return name.lower().replace(" ", "_")


def post_state(entity_id, state, attributes):
    body = json.dumps({"state": str(state), "attributes": attributes}).encode()
    req = urllib.request.Request(
        f"{API}/states/{entity_id}",
        data=body,
        method="POST",
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    urllib.request.urlopen(req, timeout=15).read()


def publish(reactors):
    for r in reactors:
        s = slug(r["name"])
        pct = round(100 * r["power"] / r["max"]) if r["max"] else 0
        post_state(
            f"sensor.{s}_effekt",
            r["power"],
            {
                "friendly_name": f"{r['name']} effekt",
                "unit_of_measurement": "MW",
                "device_class": "power",
                "state_class": "measurement",
                "icon": "mdi:atom",
                "max": r["max"],
                "utilization": pct,
                "status": r["status"],
                "attribution": ATTRIBUTION,
            },
        )
        post_state(
            f"sensor.{s}_status",
            r["status"],
            {"friendly_name": f"{r['name']} status", "icon": "mdi:atom"},
        )
    total = sum(r["power"] for r in reactors)
    cap = sum(r["max"] for r in reactors)
    post_state(
        "sensor.svensk_karnkraft_total_effekt",
        total,
        {
            "friendly_name": "Svensk kärnkraft total effekt",
            "unit_of_measurement": "MW",
            "device_class": "power",
            "state_class": "measurement",
            "capacity": cap,
            "utilization": round(100 * total / cap) if cap else 0,
            "reactors_found": len(reactors),
        },
    )


def mark_unavailable():
    for n in NAMES:
        for suffix in ("effekt", "status"):
            try:
                post_state(f"sensor.{slug(n)}_{suffix}", "unavailable", {"friendly_name": f"{n} {suffix}"})
            except Exception:
                pass


def install_card():
    if not OPTIONS.get("install_card", True):
        return
    dst_dir = "/homeassistant/www"
    try:
        os.makedirs(dst_dir, exist_ok=True)
        shutil.copyfile("/app/nordisk-karnkraft-card.js", f"{dst_dir}/nordisk-karnkraft-card.js")
        log("Kortet ligger i /config/www/nordisk-karnkraft-card.js (resurs: /local/nordisk-karnkraft-card.js)")
    except Exception as e:
        log(f"Kunde inte kopiera kortet: {e}")


def main():
    install_card()
    failures = 0
    while True:
        try:
            reactors = parse(fetch())
            if not reactors:
                raise RuntimeError("Hittade inga svenska reaktorer i svaret.")
            if len(reactors) < len(NAMES):
                log(f"Varning: hittade bara {len(reactors)} av {len(NAMES)} reaktorer.")
            publish(reactors)
            failures = 0
            log("Uppdaterade: " + ", ".join(f"{r['name']} {r['power']} MW ({r['status']})" for r in reactors))
        except Exception as e:
            failures += 1
            log(f"Fel ({failures}): {e}")
            if failures == 3:
                mark_unavailable()
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
