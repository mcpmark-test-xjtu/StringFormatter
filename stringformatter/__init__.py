"""
StringFormatter - A String Formatting Utility Library

Provides utilities for formatting and manipulating strings.
"""

__version__ = "0.1.0"

from .core import (
    Formatter,
    truncate,
    pad_left,
    pad_right,
    to_title_case
)

__all__ = [
    'Formatter',
    'truncate',
    'pad_left',
    'pad_right',
    'to_title_case'
]

