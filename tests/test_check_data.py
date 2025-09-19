import unittest
from app.utils.check_data import check_total_cost


class TestCheckTotalCost(unittest.TestCase):
    
    def test_check_total_cost_zero_quantity(self):
        result = check_total_cost(0)
        self.assertEqual(result, 0.0)
    
    def test_check_total_cost_one_staple(self):
        result = check_total_cost(1)
        self.assertEqual(result, 10.0)
    
    def test_check_total_cost_fifty_staples(self):
        result = check_total_cost(50)
        self.assertEqual(result, 500.0)
    
    def test_check_total_cost_hundred_staples(self):
        result = check_total_cost(100)
        self.assertEqual(result, 1000.0)
    
    def test_check_total_cost_101_staples(self):
        result = check_total_cost(101)
        self.assertEqual(result, 909.0)
    
    def test_check_total_cost_150_staples(self):
        result = check_total_cost(150)
        self.assertEqual(result, 1350.0)
    
    def test_check_total_cost_200_staples(self):
        result = check_total_cost(200)
        self.assertEqual(result, 1800.0)
    
    def test_check_total_cost_201_staples(self):
        result = check_total_cost(201)
        self.assertEqual(result, 1608.0)
    
    def test_check_total_cost_250_staples(self):
        result = check_total_cost(250)
        self.assertEqual(result, 2000.0)
    
    def test_check_total_cost_300_staples(self):
        result = check_total_cost(300)
        self.assertEqual(result, 2400.0)
    
    def test_check_total_cost_301_staples(self):
        result = check_total_cost(301)
        self.assertEqual(result, 2107.0)
    
    def test_check_total_cost_500_staples(self):
        result = check_total_cost(500)
        self.assertEqual(result, 3500.0)
    
    def test_check_total_cost_negative_quantity(self):
        with self.assertRaises(ValueError):
            check_total_cost(-1)


if __name__ == "__main__":
    unittest.main()