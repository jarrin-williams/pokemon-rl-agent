import unittest
from agents.value_update import update_value



class valueUpdateTests(unittest.TestCase):

    def test_value_update_returns_correct_value(self):

        old_estimate = 0.0
        learning_rate = 0.1
        observed_return = 1.0

        old_estimate = update_value(old_estimate, observed_return, learning_rate)
        self.assertAlmostEqual(old_estimate, 0.1)

        observed_return = -1.0
        old_estimate = update_value(old_estimate, observed_return, learning_rate)
        self.assertAlmostEqual(old_estimate, -0.01)


    def test_matching_return_leaves_estimate_unchanged(self):

        old_estimate = 0.5
        observed_return = 0.5
        learning_rate = 0.1
        
        old_estimate = update_value(old_estimate, observed_return, learning_rate)
        self.assertAlmostEqual(old_estimate, 0.5)