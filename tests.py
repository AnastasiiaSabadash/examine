import unittest
from app import app, calc_nth_term


class TestProgression(unittest.TestCase):
    def test_progression(self):
        self.assertEqual(calc_nth_term(1), 3)
        self.assertEqual(calc_nth_term(3), 9)

    @unittest.expectedFailure
    def test_negative_n(self):
        calc_nth_term(-1)

    def test_web(self):
        res = app.test_client().get("/?n=3")
        self.assertEqual(res.status_code, 200)
        self.assertIn("a_n=9", res.get_data(as_text=True))

    def test_web_default(self):
        res = app.test_client().get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn("n=1, a_n=3", res.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()