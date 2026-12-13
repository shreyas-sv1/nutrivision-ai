import unittest

from backend.app.config import Settings


class SettingsTests(unittest.TestCase):
    def test_origins_list_trims_trailing_slashes_and_ignores_empty_entries(self):
        settings = Settings(
            allowed_origins=(
                " https://nutrivision-ai-lime.vercel.app/ , "
                ",http://localhost:5173///,"
            )
        )

        self.assertEqual(
            settings.origins_list,
            [
                "https://nutrivision-ai-lime.vercel.app",
                "http://localhost:5173",
            ],
        )


if __name__ == "__main__":
    unittest.main()
