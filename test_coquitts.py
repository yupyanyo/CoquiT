# test_coquitts.py
"""
Tests for CoquiTTS module.
"""

import unittest
from coquitts import CoquiTTS

class TestCoquiTTS(unittest.TestCase):
    """Test cases for CoquiTTS class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CoquiTTS()
        self.assertIsInstance(instance, CoquiTTS)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CoquiTTS()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
