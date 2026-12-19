# test_ainftlink.py
"""
Tests for AINFTLink module.
"""

import unittest
from ainftlink import AINFTLink

class TestAINFTLink(unittest.TestCase):
    """Test cases for AINFTLink class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTLink()
        self.assertIsInstance(instance, AINFTLink)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTLink()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
