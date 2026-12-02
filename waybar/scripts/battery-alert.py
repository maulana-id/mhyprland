#!/usr/bin/env python3
"""Send one high-priority notification when a discharging battery reaches 5%."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess

POWER_SUPPLY = Path("/sys/class/power_supply")
STATE_HOME = Path(os.environ.get("XDG_STATE_HOME", "~/.local/state")).expanduser()
STATE_FILE = STATE_HOME / "waybar" / "battery-alert.json"
CRITICAL_PERCENT = 5


def battery_status() -> tuple[int, str] | None:
    if not POWER_SUPPLY.is_dir():
        return None

    batteries = [
        path
        for path in POWER_SUPPLY.iterdir()
        if (path / "type").is_file()
        and (path / "type").read_text(encoding="utf-8").strip() == "Battery"
    ]
    if not batteries:
        return None

    capacities = [
        int((path / "capacity").read_text(encoding="utf-8").strip())
        for path in batteries
        if (path / "capacity").is_file()
    ]
    if not capacities:
        return None

    statuses = {
        (path / "status").read_text(encoding="utf-8").strip().lower()
        for path in batteries
        if (path / "status").is_file()
    }
    if "charging" in statuses:
        status = "charging"
    elif "discharging" in statuses:
        status = "discharging"
    else:
        status = "other"

    return round(sum(capacities) / len(capacities)), status


def critical_alert_sent() -> bool:
    return STATE_FILE.exists() and STATE_FILE.read_text(encoding="utf-8").strip() == "critical"


def save_alert_state(sent: bool) -> None:
    if sent:
        STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        STATE_FILE.write_text("critical\n", encoding="utf-8")
    elif STATE_FILE.exists():
        STATE_FILE.unlink()


def main() -> int:
    battery = battery_status()
    sent = critical_alert_sent()

    if battery is None:
        save_alert_state(False)
    else:
        capacity, status = battery
        critical = status == "discharging" and capacity <= CRITICAL_PERCENT
        if critical and not sent:
            subprocess.run(
                [
                    "dunstify",
                    "--appname=Ascent",
                    "--urgency=critical",
                    "--timeout=0",
                    "--icon=battery-caution",
                    f"Battery critically low — {capacity}%",
                    "Connect the charger now to avoid losing work.",
                ],
                check=True,
            )
            save_alert_state(True)
        elif not critical:
            save_alert_state(False)

    print(json.dumps({"text": "", "tooltip": ""}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
