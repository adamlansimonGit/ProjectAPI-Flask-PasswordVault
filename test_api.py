# test_app.py
import unittest
from fastapi.testclient import TestClient
from main import app

# Define test cases for the FastAPI app
class TestFastAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    # Test the root endpoint
    def test_read_root(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "API added is running"})

# Test the process-data endpoint
if __name__ == "__main__":
    unittest.main()