from unittest import TestCase
from src.starter import antecedent_rainfall


class StarterTest(TestCase):
    def test_feature_excludes_current_day(self):
        self.assertEqual(antecedent_rainfall([1, 2, 100], 2), [None, None, 3])

    def test_missing_reading_is_not_zero(self):
        self.assertEqual(antecedent_rainfall([None, 2, 3], 2), [None, None, None])
