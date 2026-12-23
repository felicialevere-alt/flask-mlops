import unittest

from app import app


class AppTests(unittest.TestCase):
    def test_flower_prediction(self):
        with app.test_client() as client:
            response = client.post(
                "/predict",
                json={"measurements": [5.1, 3.5, 1.4, 0.2]},)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["prediction"], "setosa")