"""
Core string formatting functionality
"""
from typing import Optional, List


class Formatter:
    """
    A chainable string formatter.
    
    Args:
        text: The input string to format
        
    Example:
        >>> f = Formatter("  hello world  ")
        >>> f.trim().title().get()
        'Hello World'
    """
    
    def __init__(self, text: str) -> None:
        self._text: str = text
    
    def trim(self) -> 'Formatter':
        """
        Remove leading and trailing whitespace.
        
        Returns:
            Self for method chaining
        """
        self._text = self._text.strip()
        return self
    
    def upper(self) -> 'Formatter':
        """
        Convert to uppercase.
        
        Returns:
            Self for method chaining
        """
        self._text = self._text.upper()
        return self
    
    def lower(self) -> 'Formatter':
        """
        Convert to lowercase.
        
        Returns:
            Self for method chaining
        """
        self._text = self._text.lower()
        return self
    
    def title(self) -> 'Formatter':
        """
        Convert to title case.
        
        Returns:
            Self for method chaining
        """
        self._text = self._text.title()
        return self
    
    def truncate(self, length: int, suffix: str = "...") -> 'Formatter':
        """
        Truncate string to specified length.
        
        Args:
            length: Maximum length
            suffix: Suffix to add if truncated
            
        Returns:
            Self for method chaining
        """
        if len(self._text) > length:
            self._text = self._text[:length - len(suffix)] + suffix
        return self
    
    def replace(self, old: str, new: str) -> 'Formatter':
        """
        Replace occurrences of a substring.
        
        Args:
            old: Substring to find
            new: Replacement string
            
        Returns:
            Self for method chaining
        """
        self._text = self._text.replace(old, new)
        return self
    
    def get(self) -> str:
        """
        Get the formatted string.
        
        Returns:
            The formatted string
        """
        return self._text


def truncate(text: str, length: int, suffix: str = "...") -> str:
    """
    Truncate a string to the specified length.
    
    Args:
        text: The input string
        length: Maximum length including suffix
        suffix: String to append if truncated
        
    Returns:
        Truncated string
        
    Example:
        >>> truncate("Hello World", 8)
        'Hello...'
    """
    if len(text) <= length:
        return text
    return text[:length - len(suffix)] + suffix


def pad_left(text: str, width: int, char: str = " ") -> str:
    """
    Pad string on the left to reach specified width.
    
    Args:
        text: The input string
        width: Target width
        char: Padding character
        
    Returns:
        Left-padded string
        
    Example:
        >>> pad_left("42", 5, "0")
        '00042'
    """
    if len(text) >= width:
        return text
    return char * (width - len(text)) + text


def pad_right(text: str, width: int, char: str = " ") -> str:
    """
    Pad string on the right to reach specified width.
    
    Args:
        text: The input string
        width: Target width
        char: Padding character
        
    Returns:
        Right-padded string
        
    Example:
        >>> pad_right("hi", 5, "-")
        'hi---'
    """
    if len(text) >= width:
        return text
    return text + char * (width - len(text))


def to_title_case(text: str) -> str:
    """
    Convert string to title case.
    
    Args:
        text: The input string
        
    Returns:
        Title-cased string
        
    Example:
        >>> to_title_case("hello world")
        'Hello World'
    """
    return text.title()


def split_words(text: str) -> List[str]:
    """
    Split string into words.
    
    Args:
        text: The input string
        
    Returns:
        List of words
    """
    return text.split()


def join_words(words: List[str], separator: str = " ") -> str:
    """
    Join words with a separator.
    
    Args:
        words: List of words
        separator: String to join with
        
    Returns:
        Joined string
    """
    return separator.join(words)

