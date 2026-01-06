import unittest

class TestPackageSorting(unittest.TestCase):
    
    def test_standard_package(self):
        """Test a package that is neither bulky nor heavy"""
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
    
    def test_special_bulky_by_volume(self):
        """Test a package that is bulky due to volume"""
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
    
    def test_special_bulky_by_dimension(self):
        """Test a package that is bulky due to one dimension"""
        self.assertEqual(sort(10, 10, 150, 10), "SPECIAL")
    
    def test_special_heavy(self):
        """Test a package that is heavy but not bulky"""
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
    
    def test_rejected_both(self):
        """Test a package that is both bulky and heavy"""
        self.assertEqual(sort(200, 100, 100, 25), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases"""
        self.assertEqual(sort(100, 100, 100, 19.9), "SPECIAL")
        
        self.assertEqual(sort(149, 149, 149, 20), "SPECIAL")
        
        self.assertEqual(sort(150, 10, 10, 15), "SPECIAL")
    
    def test_zero_values(self):
        """Test with zero or negative values (edge case)"""
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")
    
    def test_very_large_values(self):
        """Test with very large values"""
        self.assertEqual(sort(1000, 1000, 1000, 15), "SPECIAL")
        
        self.assertEqual(sort(10, 10, 10, 1000), "SPECIAL")

def run_tests():
    """Run the test suite"""
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPackageSorting)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n" + "="*50)
    print("Example Package Sorting Results:")
    print("="*50)
    
    examples = [
        ("Small light package", (10, 10, 10, 5), "STANDARD"),
        ("Bulky by volume", (100, 100, 100, 10), "SPECIAL"),
        ("Bulky by dimension", (10, 10, 150, 10), "SPECIAL"),
        ("Heavy only", (10, 10, 10, 20), "SPECIAL"),
        ("Both bulky and heavy", (200, 100, 100, 25), "REJECTED"),
    ]
    
    for desc, params, expected in examples:
        result = sort(*params)
        status = "✓" if result == expected else "✗"
        print(f"{status} {desc}: {result}")

if __name__ == "__main__":
    run_tests()