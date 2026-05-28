import unittest
from mean_var_std import calculate

class TestCase(unittest.TestCase):
    def test(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['mean'][2], 4)

if __name__ == "__main__":
    unittest.main()