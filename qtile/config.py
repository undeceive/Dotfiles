import subprocess
from libqtile import hook
from layouts import layouts
from libqtile import layout
from keys import keys
from groups import groups
from screens import screens
import os

auto_fullscreen = True
focus_on_window_activation = "smart"


@hook.subscribe.startup_once
def autostart():
    subprocess.Popen([
        "feh",
        "--bg-fill",
        "/home/x3c1a/Pictures/Wallpapers/0001.jpg"
    ])


# Optional: Floating layout rules
floating_layout = layout.Floating(
    float_rules=[
        {"wmclass": "confirm"},
        {"wmclass": "dialog"},
        {"wmclass": "download"},
        {"wmclass": "error"},
        {"wmclass": "file_progress"},
        {"wmclass": "notification"},
        {"wmclass": "splash"},
        {"wmclass": "toolbar"},
    ]
)
