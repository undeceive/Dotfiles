from libqtile.config import Screen
from libqtile import bar
from bar import make_widgets

screens = [
    Screen(
        top=bar.Bar(
            make_widgets(),
            30,  # height
            background="#00000000",  # transparent bar
        )
    )
]

