import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from backend.app.routes import bodyfat_routes


class BodyFatServiceSingletonTests(unittest.TestCase):
    def setUp(self):
        self.previous_service = bodyfat_routes._bodyfat_service
        bodyfat_routes._bodyfat_service = None

    def tearDown(self):
        bodyfat_routes._bodyfat_service = self.previous_service

    def test_service_is_created_lazily_and_reused(self):
        with patch.object(bodyfat_routes, "BodyFatService") as service_factory:
            self.assertEqual(service_factory.call_count, 0)

            first = bodyfat_routes.get_bodyfat_service()
            second = bodyfat_routes.get_bodyfat_service()

        self.assertIs(first, second)
        service_factory.assert_called_once_with()

    def test_concurrent_calls_create_only_one_service(self):
        callers = 8
        barrier = threading.Barrier(callers)

        def get_service():
            barrier.wait()
            return bodyfat_routes.get_bodyfat_service()

        with patch.object(bodyfat_routes, "BodyFatService") as service_factory:
            with ThreadPoolExecutor(max_workers=callers) as executor:
                services = list(executor.map(lambda _: get_service(), range(callers)))

        self.assertTrue(all(service is services[0] for service in services))
        service_factory.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
