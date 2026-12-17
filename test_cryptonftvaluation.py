# test_cryptonftvaluation.py
"""
Tests for CryptoNFTValuation module.
"""

import unittest
from cryptonftvaluation import CryptoNFTValuation

class TestCryptoNFTValuation(unittest.TestCase):
    """Test cases for CryptoNFTValuation class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTValuation()
        self.assertIsInstance(instance, CryptoNFTValuation)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTValuation()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
