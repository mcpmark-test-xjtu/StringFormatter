"""
Tests for core formatting functionality
"""
import unittest
from stringformatter import Formatter, truncate, pad_left, pad_right, to_title_case


class TestFormatter(unittest.TestCase):
    """Tests for Formatter class"""
    
    def test_trim(self) -> None:
        """Test trim method"""
        f = Formatter("  hello  ")
        self.assertEqual(f.trim().get(), "hello")
    
    def test_upper(self) -> None:
        """Test upper method"""
        f = Formatter("hello")
        self.assertEqual(f.upper().get(), "HELLO")
    
    def test_lower(self) -> None:
        """Test lower method"""
        f = Formatter("HELLO")
        self.assertEqual(f.lower().get(), "hello")
    
    def test_title(self) -> None:
        """Test title method"""
        f = Formatter("hello world")
        self.assertEqual(f.title().get(), "Hello World")
    
    def test_truncate(self) -> None:
        """Test truncate method"""
        f = Formatter("Hello World")
        self.assertEqual(f.truncate(8).get(), "Hello...")
    
    def test_chaining(self) -> None:
        """Test method chaining"""
        f = Formatter("  HELLO world  ")
        result = f.trim().lower().title().get()
        self.assertEqual(result, "Hello World")


class TestHelperFunctions(unittest.TestCase):
    """Tests for helper functions"""
    
    def test_truncate(self) -> None:
        """Test truncate function"""
        self.assertEqual(truncate("Hello World", 8), "Hello...")
        self.assertEqual(truncate("Hi", 10), "Hi")
    
    def test_pad_left(self) -> None:
        """Test pad_left function"""
        self.assertEqual(pad_left("42", 5, "0"), "00042")
        self.assertEqual(pad_left("hello", 3), "hello")
    
    def test_pad_right(self) -> None:
        """Test pad_right function"""
        self.assertEqual(pad_right("hi", 5, "-"), "hi---")
    
    def test_to_title_case(self) -> None:
        """Test to_title_case function"""
        self.assertEqual(to_title_case("hello world"), "Hello World")


if __name__ == "__main__":
    unittest.main()

