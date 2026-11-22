# Ascent

**A polished, theme-aware Hyprland desktop for Wayland.**

Ascent combines Hyprland, Waybar, Kitty, Hyprlock, Dunst, Hyprpaper, and Hyprlauncher with a shared palette system. The Hypr Control Center lets you change themes, wallpapers, bar layouts, desktop effects, keybinds, application themes, and login settings from one place. A searchable emoji picker is one shortcut away, and the Waybar includes weather, notification history and system controls.

![Ascent desktop](hypr/assets/screenshot-desktop.png)

## Demo

### 1. Choose a theme

Open the Control Center or cycle themes with the keyboard:

```bash
hypr-control-center --tab theme
# SUPER + ALT + T cycles themes
# SUPER + SHIFT + T opens Theme controls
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

Use the Control Center to change gaps, borders, rounding, blur, animations, shadows, and Waybar layout. Changes are rendered into the active configuration.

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
| ![Hyprlauncher](hypr/assets/screenshot-hyprlauncher.png) | ![Dunst notifications](hypr/assets/screenshot-dunst.png) |
| Application launcher | Notification style |
| ![System resources](hypr/assets/screenshot-resources.png) | ![Power confirmation](hypr/assets/screenshot-power-confirm.png) |
| System resource widget | Power confirmation |
| ![SDDM greeter](hypr/assets/screenshot-sddm.png) | ![Control Center themes](hypr/assets/screenshot-themes.png) |
| Themed SDDM login greeter | Control Center themes |
| ![Login controls](hypr/assets/screenshot-login.png) | ![Application themes](hypr/assets/screenshot-apps.png) |
| SDDM login, autologin and on-screen keyboard | GTK and Eclipse application themes |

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

Available appearance options are `blur`, `animations`, `shadow`, `rounding`, `gaps_in`, `gaps_out`, and `border_size`.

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

### Control Center

```bash
hypr-control-center --tab theme
hypr-control-center --tab wallpaper
hypr-control-center --tab bar
hypr-control-center --tab desktop
hypr-control-center --tab keybinds
hypr-control-center --tab login
hypr-control-center --tab apps
```

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `SUPER + Enter` | Open Kitty |
| `SUPER + E` | Open Dolphin |
| `SUPER + R` | Open Hyprlauncher |
| `SUPER + C` | Close the active window |
| `SUPER + V` | Toggle floating |
| `SUPER + L` | Lock the screen |
| `SUPER + 1`–`0` | Switch workspace |
| `SUPER + Shift + 1`–`0` | Move window to workspace |
| `SUPER + Arrow keys` | Move window focus |
| `SUPER + S` | Toggle the scratchpad workspace |
| `SUPER + Shift + S` | Move a window to the scratchpad |
| `SUPER + Shift + T` | Open Theme controls |
| `SUPER + Shift + W` | Open Wallpaper controls |
| `SUPER + Alt + T` | Cycle themes |
| `SUPER + Alt + B` | Open Waybar layout controls |
| `SUPER + Shift + E` | Open emoji picker |
| `SUPER + Shift + P` | Pick a colour |
| `SUPER + Shift + S` | Screenshot a region to the clipboard |
| `Print` | Screenshot a region |
| `SUPER + Print` | Screenshot a region to the clipboard |
| `SUPER + Shift + N` | Pause notifications |
| `SUPER + Shift + R` | Reload Hyprland |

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

### Hypridle brightness restoration

Use the enabled user service instead of starting `hypridle` manually. Running two idle daemons can overwrite the saved brightness level.

### Reapply generated configuration

```bash
theme-switch apply
~/.config/waybar/scripts/start-waybar
```

Reload Hyprland with `SUPER + Shift + R`.

## Repository layout

```text
hypr/       Hyprland, lock, wallpaper, launcher, idle, and theme configuration
waybar/     Waybar configuration, presets, and launcher scripts
kitty/      Kitty terminal configuration
dunst/      Dunst notification configuration
README.md   Project documentation
```
