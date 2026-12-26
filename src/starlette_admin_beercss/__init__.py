"""Beer CSS (Material Design 3) for starlette-admin."""

__version__ = "0.1.0"

from .classes import BeerCssClasses
from .domain.errors import ThemeError
from .icons import BeerCssIcons
from .theme import BeerCssConfig, BeerCssTheme

__all__ = ["BeerCssClasses", "BeerCssConfig", "BeerCssIcons", "BeerCssTheme", "ThemeError"]
