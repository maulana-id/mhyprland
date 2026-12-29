# Ascent

**A polished, theme-aware Hyprland desktop for Wayland.**

Ascent combines Hyprland, Waybar, Kitty, Hyprlock, Dunst, Hyprpaper, and Hyprlauncher with a shared palette system. The Hypr Control Center lets you change themes, wallpapers, bar layouts, desktop effects, keybinds, application themes, and login settings from one place. A searchable emoji picker is one shortcut away, and the Waybar includes weather, notification history and system controls.

![Ascent desktop](hypr/assets/screenshot-desktop.png)

On an empty workspace, a translucent clock slides down below Waybar. It hides when a window appears and tracks each monitor independently.

![Clock on an empty workspace](hypr/assets/screenshot-empty-workspace-clock.png)

## Demo

### 1. Choose a theme

Open the Control Center or cycle themes with the keyboard:

```bash
hypr-control-center --tab theme
# SUPER + ALT + T cycles themes
# SUPER + SHIFT + T opens Desktop look & feel controls
```

![Hypr Control Center themes](hypr/assets/screenshot-themes.png)

### 2. Set a wallpaper

Choose a single image or start a slideshow:

```bash
wallpaper-set ~/Pictures/Wallpapers/image.png
wallpaper-set --random
wallpaper-set --directory ~/Pictures/Wallpapers
```

![Wallpaper picker](hypr/assets/screenshot-wallpaper.png)

### 3. Arrange the desktop

Use the Control Center to change gaps, borders, rounding, opacity, blur quality, animations, shadows, and Waybar appearance. Changes are rendered into the active configuration; Waybar restarts automatically when its geometry or presentation settings change.

![Desktop controls](hypr/assets/screenshot-desktop.png)

### 4. Quick desktop controls

The desktop menu provides theme cycling, wallpaper selection, Waybar layouts, screenshots, locking, notifications, and power actions.

![Desktop control menu](hypr/assets/screenshot-control-menu.png)

The Control Center also has **Login** and **Apps** pages for SDDM/autologin and for
matching GTK/Eclipse application themes to the desktop palette.

## Screenshots

| Desktop and shell | Applications and services |
|:---:|:---:|
| ![Waybar](hypr/assets/screenshot-waybar.png) | ![Kitty terminal](hypr/assets/screenshot-kitty.png) |
| Waybar with weather, notifications, controls and live resources | Kitty terminal |
| ![Ascent application launcher](hypr/assets/screenshot-ascent-app-launcher.png) | ![Dunst notifications](hypr/assets/screenshot-dunst.png) |
| App launcher with icons, initial list and search | Notification style |
| ![System resources](hypr/assets/screenshot-resources.png) | ![Power confirmation](hypr/assets/screenshot-power-confirm.png) |
| System resource widget | Power confirmation |
| ![SDDM greeter](hypr/assets/screenshot-sddm.png) | ![Control Center themes](hypr/assets/screenshot-themes.png) |
| Themed SDDM login greeter | Control Center themes |
| ![Login controls](hypr/assets/screenshot-login.png) | ![Application themes](hypr/assets/screenshot-apps.png) |
| SDDM login, autologin and on-screen keyboard | GTK and Eclipse application themes |

The Ascent application launcher starts with your installed apps, shows their desktop icons, filters as you type, and opens an app when you click it or press Enter. `SUPER + R` and the Waybar launcher button open it; right-clicking the Waybar launcher still opens Kitty. Hyprlauncher remains available for the clipboard picker.

### Emoji picker

`SUPER + SHIFT + E` opens a searchable Unicode emoji picker. Click an emoji or press
Enter to copy it to the clipboard; Esc closes the picker.

![Emoji picker](hypr/assets/screenshot-emoji.png)

## Requirements

- A recent Hyprland build (0.55 or newer) with Lua configuration support
- Python 3.11 or newer with PyGObject/GTK 3
- A Nerd Font
- Waybar, Kitty, Hyprlock, Hypridle, Hyprlauncher, Hyprshutdown, Hyprsunset, Hyprpolkitagent
- Dunst, grim, slurp, wl-clipboard, cliphist
- brightnessctl, playerctl, btop, cava
- ImageMagick, hyprpaper, hyprpicker

## Installation

The repository is designed to live at `~/.config`.

```bash
# Back up an existing configuration first.
mv ~/.config ~/.config.backup

git clone https://github.com/maulana-id/mhyprland.git ~/.config
~/.config/hypr/scripts/bootstrap
```

Bootstrap is safe to rerun. It installs Nerd Fonts, prepares the default wallpaper, renders theme files, installs missing local extras when possible, and starts the desktop services.

The empty workspace clock requires GTK 3, Python GI, Python Cairo, and GTK layer shell (including its GI typelib). On Debian, bootstrap can install missing layer shell files into `~/.local`; alternatively install `python3-gi python3-cairo libgtk-layer-shell0 gir1.2-gtklayershell-0.1` with your package manager. Restart Hyprland after installation to start the clock.

On Debian, the main system packages can be installed with:

```bash
sudo apt update
sudo apt install hyprland waybar kitty hyprlock hypridle hyprlauncher hyprshutdown \
  hyprsunset hyprpolkitagent dunst grim slurp wl-clipboard cliphist brightnessctl \
  playerctl btop cava imagemagick python3-gi hyprpaper hyprpicker
```

Install helper commands into `~/.local/bin`:

```bash
~/.config/hypr/scripts/install-cli
```

Then open Hyprland and start the Control Center:

```bash
hypr-control-center
```

## Login

### Start Hyprland from TTY

For a terminal login with no display manager:

```bash
sudo ~/.config/hypr/scripts/setup-autologin
sudo reboot
```

This configures tty1 autologin and starts Hyprland from `~/.bash_profile`. To undo the setup, remove `/etc/systemd/system/getty@tty1.service.d/autologin.conf`, reload systemd, and remove the `>>> hypr-autologin >>>` block from `~/.bash_profile`.

### Use the themed SDDM greeter

```bash
sudo apt update
sudo apt install sddm qml6-module-qtquick-controls qml6-module-qtquick-window
sudo ~/.config/hypr/scripts/install-sddm
sudo reboot
```

The SDDM installer copies the tracked Ascent theme, configures the current wallpaper, and enables SDDM. After changing themes or wallpapers, rerun:

```bash
theme-switch apply
sudo ~/.config/hypr/scripts/install-sddm
```

## Essential commands

### Themes

```bash
theme-switch list
theme-switch set nord
theme-switch next
theme-switch prev
theme-switch apply
theme-switch status --pretty
theme-switch option blur on
```

The Desktop page also controls active and inactive opacity, blur size and passes, plus Waybar opacity, height, vertical width, spacing, font size, module gaps and padding, and outline. Window rounding drives the Waybar shell corners and restarts Waybar when changed. Its **Reset to defaults** button restores the page’s compositor and Waybar appearance settings in one apply.

The bundled default wallpaper is `hypr/assets/ascent.jpg`. Bootstrap copies it to `~/Pictures/Wallpapers/ascent.jpg` without replacing an existing file.

The `theme-switch option` command accepts the compositor, Waybar, and Cava settings, for example:

```bash
theme-switch option rounding 12
theme-switch option bar_font_size 15
theme-switch option inactive_opacity 85
```

### What reloads when settings change

| Change | Apply behavior |
|---|---|
| Window geometry, opacity, blur, animations | Hyprland reloads the generated config |
| Rounding, shadows, or Waybar appearance | Waybar restarts automatically when it is running |
| Theme palette | Waybar style, Kitty, Dunst, and Hyprland reload; Kitty/Dunst reload only when running |
| Hyprlock or Hyprtoolkit palette | New launches read the generated config; restart an already-open app |
| Waybar layout or position | Waybar restarts with the selected preset |
| Wallpaper or slideshow | Hyprpaper restarts with the generated wallpaper config |
| Cava or weather settings | The running Waybar module refreshes. Waybar restarts if Cava's slot needs to be restored. |
| GTK or Eclipse theme | GTK updates new windows; Eclipse may need to restart |
| SDDM theme files | Applied at the next greeter start; use the Login page to install the updated greeter theme |

The Default Waybar layout includes a system tray for apps that provide a tray icon. If KDE's background daemon owns the tray watcher without loading its watcher module, the Waybar launcher loads that module before starting the bar. Apps started before the watcher was repaired may need to be restarted to register their icons.

### Wallpapers

```bash
wallpaper-set ~/Pictures/Wallpapers/image.png
wallpaper-set --random
wallpaper-set --directory ~/Pictures/Wallpapers
wallpaper-set --fit contain ~/Pictures/Wallpapers/image.png
wallpaper-set --list
```

### Waybar

```bash
waybar-mode --list
waybar-mode --layout compact --position top
waybar-mode --layout minimal --position bottom
```

Auto-hide is in **Control Center → Waybar → Auto-hide**, or:

```bash
theme-switch option bar_autohide on
theme-switch option bar_autohide off
```

With it enabled, Waybar starts hidden and the `waybar/scripts/waybar-autohide`
daemon reveals it when the pointer reaches the bar edge. The visible bar is
non-exclusive, so it overlays windows instead of resizing them; moving the pointer
away hides it again. The daemon is per Hyprland session and ignores stale Waybar
zombie processes.

Waybar 0.12 only exposes visibility through its internal `SIGUSR1` opacity toggle,
which bypasses Hyprland's layer animations. The show/hide is therefore instant; a
slide/fade animation would need a patched Waybar.

### Control Center

```bash
hypr-control-center --tab theme
hypr-control-center --tab desktop
hypr-control-center --tab wallpaper
hypr-control-center --tab bar
hypr-control-center --tab keybinds
hypr-control-center --tab login
hypr-control-center --tab apps
```

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `SUPER + Enter` | Open Kitty |
| `SUPER + E` | Open Dolphin |
| `SUPER + R` | Open Ascent application launcher |
| `SUPER + C` | Close the active window |
| `SUPER + V` | Toggle floating |
| `SUPER + L` | Lock the screen |
| `SUPER + SHIFT + HOME` | Turn displays off or wake them at full brightness, including on the lock screen |
| `SUPER + 1`–`0` | Switch workspace |
| `SUPER + Shift + 1`–`0` | Move window to workspace |
| `SUPER + Arrow keys` | Move window focus |
| `SUPER + S` | Toggle the scratchpad workspace |
| `SUPER + Ctrl + S` | Move a window to the scratchpad |
| Laptop power button (`XF86PowerOff`) | Open power confirmation in Hyprland |
| `SUPER + Shift + T` | Open Desktop look & feel controls |
| `Left-click + drag PiP` | Move a browser Picture-in-Picture window |
| `SUPER + Shift + W` | Open Wallpaper controls |
| `SUPER + Alt + T` | Cycle themes |
| `SUPER + Alt + B` | Open Waybar layout controls |
| `SUPER + Shift + E` | Open emoji picker |
| `SUPER + Shift + P` | Pick a colour |
| `SUPER + K` | Find active shortcuts and review possible conflicts |
| `SUPER + Ctrl + C` | Open the Capture menu |
| `SUPER + Shift + S` | Screenshot a region to the clipboard |
| `Print` | Screenshot a region |
| `SUPER + Print` | Screenshot a region to the clipboard |
| `SUPER + Shift + N` | Pause notifications |
| `SUPER + Shift + R` | Reload Hyprland and show a notification |

## Capture and System Check

Open **Capture** with `SUPER + Ctrl + C` or from the Waybar desktop controls menu. Annotate a region with Swappy, copy a region to the clipboard, or save and copy the focused window or monitor. Saved images go to `Pictures/Screenshots` in your configured user folders.

Choose **Record a region without audio** to make an MP4 in `Videos/Recordings`. Click **● REC** in Waybar or choose **Stop recording** from Capture to finish the file. On Debian, install `wf-recorder` for recording and `swappy` for annotation.

**System Check** in Control Center or the Waybar desktop controls menu reports Hyprland configuration errors, duplicate bindings, the status of idle and audio services, portal availability, the visualizer slot, and capture dependencies. **Copy report** copies the results for troubleshooting. Portal service status does not verify that a specific app can share its screen.

The **Keybinds** page reads live Hyprland bindings. Search by action, chord, submap, or `conflict`. Use **Refresh** after changing shortcuts while the page is open.

## Battery alerts

While discharging, the Waybar battery indicator pulses gold below 20% and switches to a faster red blink at 5%. At 5% or lower, Ascent sends a high-urgency Dunst notification once; it can notify again after charging or recovering above 5%. The hidden Waybar monitor checks every 30 seconds.

## Customization

- **Themes:** `hypr/themes/*.toml`
- **Theme templates:** `hypr/templates/`
- **Waybar presets:** `waybar/presets/`
- **Hyprland config:** `hypr/hyprland.lua`
- **Wallpapers:** `~/Pictures/Wallpapers/`

Machine-specific state is stored separately from tracked configuration:

- `hypr/theme-state.local.json`
- `waybar/cava-state.json`

Delete these files to restore default theme and Waybar state. Run `theme-switch apply` after editing tracked theme templates or theme files.

## Troubleshooting

### Waybar is not updating or responding

Start Waybar with the repository launcher:

```bash
~/.config/waybar/scripts/start-waybar
```

Do not enable `waybar.service`; it starts a bare Waybar process instead of the Hyprland IPC-compatible launcher used by this configuration.

### Waybar or Hyprpaper logs

```bash
tail -f ~/.cache/waybar.log
tail -f ~/.cache/waybar-ipc-proxy.log
```

### Hypridle display wake

Hypridle dims the laptop panel after 2.5 minutes, locks after 5 minutes, and blanks the screen after 5.5 minutes. Blanking a laptop with a controllable backlight leaves its internal display output active to avoid black screens on DPMS wake. External displays still use DPMS.

Input after idle restores the previous laptop brightness. Unlocking and resuming from suspend also trigger a wake. `SUPER + SHIFT + HOME` toggles the displays even while locked. When it turns them on, it sets the laptop backlight and Hyprsunset software brightness to 100%. External monitor brightness stays at the level set on the monitor.

Use `systemctl --user restart hypridle.service` after editing `hypr/hypridle.conf`. To diagnose a wake problem, check `journalctl --user -u hypridle -b`, `hyprctl monitors`, and `brightnessctl -c backlight info`.

### Reapply generated configuration

```bash
theme-switch apply
~/.config/waybar/scripts/start-waybar
```

Reload Hyprland with `SUPER + Shift + R`. A notification appears when the reload command completes, or reports an error if it fails.

Browser Picture-in-Picture windows stay opaque and undimmed when unfocused. Drag one with the left mouse button; ordinary clicks on other windows continue to work normally.

During a Hyprland session, a transient systemd user unit holds a power-key inhibitor so logind does not power off immediately. Hyprland routes `XF86PowerOff` through the same confirmation gate as the Waybar power button; confirming opens `hyprshutdown` power options. The inhibitor stops with the Hyprland session.

## Repository layout

```text
hypr/       Hyprland, lock, wallpaper, launcher, idle, and theme configuration
waybar/     Waybar configuration, presets, and launcher scripts
kitty/      Kitty terminal configuration
dunst/      Dunst notification configuration
README.md   Project documentation
```
