# xaloAC
"""GUI Themes"""
from .dark_theme import DarkTheme
from .light_theme import LightTheme

THEMES = {
    "dark": DarkTheme,
    "light": LightTheme,
}

def get_theme(name: str):
    return THEMES.get(name, DarkTheme)