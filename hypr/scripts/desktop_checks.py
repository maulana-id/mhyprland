"""Read live Hyprland shortcuts and check Ascent desktop services."""

import json
import os
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from typing import NamedTuple

import theme_engine as engine


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, timeout=3, check=False)


class Shortcut(NamedTuple):
    keys: str
    action: str
    scope: str
    conflict: bool


def live_shortcuts() -> list[Shortcut]:
    result = run("hyprctl", "-j", "binds")
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "Could not read active Hyprland shortcuts.")
    binds = json.loads(result.stdout)
    modifiers = ((6, "SUPER"), (2, "CTRL"), (3, "ALT"), (0, "SHIFT"),
                 (1, "CAPS"), (4, "MOD2"), (5, "MOD3"), (7, "MOD5"))

    def signature(bind):
        keycode = bind["keycode"]
        key = f"code:{keycode}" if keycode else bind["key"].casefold()
        return (bind["submap"], bind["modmask"], key, bind["release"], bind["mouse"],
                bind.get("longPress", False), bind.get("click", False), bind.get("drag", False))

    counts = Counter(signature(bind) for bind in binds if not bind.get("catch_all"))
    shortcuts = []
    for bind in binds:
        scope, mask, key, release, *_flags = signature(bind)
        keys = [name for bit, name in modifiers if mask & (1 << bit)]
        keys.append(bind["key"] or key or "Any key")
        action = bind.get("description") or (
            "Unlabelled action" if bind["dispatcher"] == "__lua" else
            " ".join(filter(None, (bind["dispatcher"], bind.get("arg"))))
        )
        scope = scope or "Default"
        if release:
            scope += " · On release"
        shortcuts.append(Shortcut(" + ".join(keys), action, scope, counts[signature(bind)] > 1))
    return sorted(shortcuts, key=lambda row: (not row.conflict, row.keys.casefold()))


def system_checks():
    """Yield status rows with a reason or a concrete troubleshooting step."""
    try:
        result = run("hyprctl", "configerrors")
        error = (result.stdout or result.stderr).strip()
        yield "Hyprland config", "Check" if error or result.returncode else "OK", error or (
            "Could not contact Hyprland." if result.returncode else "Hyprland reports no configuration errors."
        )
        count = sum(row.conflict for row in live_shortcuts())
        yield "Shortcut conflicts", "Check" if count else "OK", (
            f"{count} bindings share a shortcut. Open Keybinds to see them." if count else
            "No duplicate bindings with matching triggers in the same submap."
        )
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        yield "Hyprland session", "Check", str(exc)

    units = ("hypridle", "pipewire", "wireplumber", "xdg-desktop-portal",
             "xdg-desktop-portal-hyprland", "xdg-desktop-portal-gtk")
    try:
        result = run("systemctl", "--user", "is-active", *(f"{unit}.service" for unit in units))
        states = result.stdout.splitlines()
        if len(states) != len(units):
            raise RuntimeError(result.stderr.strip() or "Could not read user services.")
        for unit, status in zip(units, states):
            if status == "active":
                yield unit, "OK", "Service is active."
            elif unit.startswith("xdg-desktop-portal"):
                yield unit, "Info", f"Service is {status}. Open a screen share or file picker to activate the portal."
            else:
                yield unit, "Check", f"Service is {status}. See journalctl --user -u {unit}.service -b."
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        yield "User services", "Check", str(exc)

    try:
        yield from check_visualizer()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        yield "Waybar visualizer", "Check", str(exc)

    helpers = {"grim": "screenshots", "slurp": "area selection", "swappy": "annotation",
               "wl-copy": "clipboard", "wf-recorder": "screen recording"}
    missing = [f"{tool} ({feature})" for tool, feature in helpers.items() if not shutil.which(tool)]
    yield "Capture tools", "Check" if missing else "OK", (
        "Install " + ", ".join(missing) + "." if missing else "Screenshot and screen recording tools are available."
    )


def check_visualizer():
    if run("pgrep", "-u", str(os.getuid()), "-x", "waybar").returncode:
        yield "Waybar", "Check", "Waybar is stopped. Use Restart Waybar on the Waybar page."
    else:
        yield "Waybar", "OK", "Waybar is running."
    state = engine.load_state()
    if not state.get("cava_enabled", True):
        yield "Waybar visualizer", "Info", "Disabled in Visualizer settings."
        return
    config = json.loads((engine.WAYBAR / "config.jsonc").read_text())
    preset = json.loads(engine._waybar_preset_path(state.get("waybar_layout", "default")).read_text())
    sections = ("modules-left", "modules-center", "modules-right")
    if config.get("position") in {"left", "right"} or not any("custom/cava" in preset.get(s, []) for s in sections):
        yield "Waybar visualizer", "Info", "Select a top or bottom bar with the Default, Compact, or Focus layout."
    elif not any("custom/cava" in config.get(s, []) for s in sections):
        yield "Waybar visualizer", "Check", "Waybar is missing the slot. Enable Visualizer, then reapply the Waybar layout."
    elif not (shutil.which("cava") or (Path.home() / ".local/bin/cava").is_file()):
        yield "Waybar visualizer", "Check", "Install cava to capture audio."
    else:
        yield "Waybar visualizer", "OK", "The module is configured and CAVA is installed."
