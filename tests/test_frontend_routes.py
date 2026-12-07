import sys
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

PROJECT = Path(__file__).resolve().parents[1] / "crowd-anomaly-detection (1)" / "crowd-anomaly-detection"
sys.path.insert(0, str(PROJECT))

from backend.server import app


class FrontendRouteTests(unittest.TestCase):
    def test_runtime_config_is_served_for_the_frontend(self):
        response = TestClient(app).get("/runtime-config.js")

        self.assertEqual(response.status_code, 200)
        self.assertIn("window.SENTRY_API_URL", response.text)


if __name__ == "__main__":
    unittest.main()
