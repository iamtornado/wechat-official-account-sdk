"""Theme definitions and management for WeChat formatting."""

from dataclasses import dataclass
from typing import Dict
import os
from pathlib import Path

@dataclass
class Theme:
    """Represents a theme for formatting articles."""
    id: str
    name: str
    description: str
    css_path: str

    def load_css(self) -> str:
        """Load the CSS content for this theme."""
        with open(self.css_path, 'r', encoding='utf-8') as f:
            return f.read()

# Get the directory where this module is located
_MODULE_DIR = Path(__file__).parent

# Define available themes
_THEMES: Dict[str, Theme] = {
    "default": Theme(
        id="default",
        name="Default",
        description="A clean, classic layout ideal for long-form reading.",
        css_path=str(_MODULE_DIR / "themes" / "default.css")
    ),
    "orangeheart": Theme(
        id="orangeheart",
        name="OrangeHeart",
        description="A vibrant and elegant theme in warm orange tones.",
        css_path=str(_MODULE_DIR / "themes" / "orangeheart.css")
    ),
    "rainbow": Theme(
        id="rainbow",
        name="Rainbow",
        description="A colorful, lively theme with a clean layout.",
        css_path=str(_MODULE_DIR / "themes" / "rainbow.css")
    ),
    "lapis": Theme(
        id="lapis",
        name="Lapis",
        description="A minimal and refreshing theme in cool blue tones.",
        css_path=str(_MODULE_DIR / "themes" / "lapis.css")
    ),
    "pie": Theme(
        id="pie",
        name="Pie",
        description="Inspired by sspai.com and Misty — modern, sharp, and stylish.",
        css_path=str(_MODULE_DIR / "themes" / "pie.css")
    ),
    "maize": Theme(
        id="maize",
        name="Maize",
        description="A crisp, light theme with a soft maize palette.",
        css_path=str(_MODULE_DIR / "themes" / "maize.css")
    ),
    "purple": Theme(
        id="purple",
        name="Purple",
        description="Clean and minimalist, with a subtle purple accent.",
        css_path=str(_MODULE_DIR / "themes" / "purple.css")
    ),
    "phycat": Theme(
        id="phycat",
        name="phycat",
        description="物理猫-薄荷：a mint-green theme with clear structure and hierarchy.",
        css_path=str(_MODULE_DIR / "themes" / "phycat.css")
    ),
}

def get_available_themes() -> Dict[str, Theme]:
    """Get all available themes."""
    return _THEMES.copy()

def get_theme(theme_id: str) -> Theme:
    """Get a specific theme by ID."""
    if theme_id not in _THEMES:
        raise ValueError(f"Theme '{theme_id}' not found. Available themes: {list(_THEMES.keys())}")
    return _THEMES[theme_id]

def get_theme_by_name(theme_name: str) -> Theme:
    """Get a theme by name (case-insensitive)."""
    for theme in _THEMES.values():
        if theme.name.lower() == theme_name.lower():
            return theme
    raise ValueError(f"Theme with name '{theme_name}' not found")