from libqtile import widget
from dracula_colors import colors

def make_widgets():
    return [
        widget.Spacer(length=5),
        widget.WindowName(foreground=colors["fg"]),
        widget.Spacer(length=5),
        widget.Clock(format="%Y-%m-%d %H:%M", foreground=colors["cyan"]),
    ]

