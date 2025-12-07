import unittest
from app import app

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_add(self):
        response = self.app.get('/calc/add?a=5&b=3')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Result: 8.0', response.data.decode())

    def test_add_no_params(self):
        response = self.app.get('/calc/add')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Result: 0.0', response.data.decode())

    def test_multiply(self):
        response = self.app.get('/calc/multiply?a=4&b=2')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Result: 8.0', response.data.decode())

    def test_invalid_input(self):
        response = self.app.get('/calc/add?a=abc&b=3')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Error', response.data.decode())

if __name__ == '__main__':
    unittest.main()