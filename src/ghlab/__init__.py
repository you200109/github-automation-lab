"""Small, dependency-free risk math helpers used by the automation lab."""

from .risk import activation_price, position_size, trailing_stop

__all__ = ["activation_price", "position_size", "trailing_stop"]
__version__ = "0.1.0"
