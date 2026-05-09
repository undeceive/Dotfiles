from libqtile.config import Key
from libqtile.lazy import lazy
from libqtile import qtile
from groups import groups

mod = "mod4"  # Super key

keys = [
    # Close window
    Key(["shift", mod], "c", lazy.window.kill(), desc="Close focused window"),

    # Launch Brave
    Key(["shift", mod], "b", lazy.spawn("brave"), desc="Launch Brave"),

    # Launch Steam
    Key(["shift", mod], "s", lazy.spawn("steam"), desc="Launch Steam"),

    # Rofi launcher
    Key(["shift", mod], "r", lazy.spawn("rofi -show drun"), desc="Launch Rofi"),
]

# Add Ctrl+1–5 to switch to groups
for i, group in enumerate(groups, start=1):
    keys.append(Key(["control"], str(i), lazy.group[group.name].toscreen(), desc=f"Switch to group {i}"))

