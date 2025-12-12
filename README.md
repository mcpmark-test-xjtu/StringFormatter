# StringFormatter

A simple string formatting utility library for Python.

## Features

- Chainable formatter class
- Common string operations
- Type annotations throughout

## Installation

```bash
pip install -e .
```

## Usage

```python
from stringformatter import Formatter, truncate, pad_left

# Chainable formatting
f = Formatter("  hello world  ")
result = f.trim().title().get()
print(result)  # "Hello World"

# Helper functions
print(truncate("Hello World", 8))  # "Hello..."
print(pad_left("42", 5, "0"))  # "00042"
```

## API Reference

- `Formatter.trim()` - Remove whitespace
- `Formatter.upper()` - Convert to uppercase
- `Formatter.lower()` - Convert to lowercase
- `Formatter.title()` - Convert to title case
- `truncate(text, length)` - Truncate string
- `pad_left(text, width, char)` - Left pad
- `pad_right(text, width, char)` - Right pad

## License

MIT License

