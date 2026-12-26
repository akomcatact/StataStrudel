# test_statastrudel.py
"""
Tests for StataStrudel module.
"""

import unittest
from statastrudel import StataStrudel

class TestStataStrudel(unittest.TestCase):
    """Test cases for StataStrudel class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = StataStrudel()
        self.assertIsInstance(instance, StataStrudel)
        
    def test_run_method(self):
        """Test the run method."""
        instance = StataStrudel()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
