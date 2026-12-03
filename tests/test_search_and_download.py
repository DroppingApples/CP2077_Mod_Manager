import unittest
from shutil import rmtree

from model import Model, SearchResult


# TODO: More tests ;)
class TestSearchAndDownload(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.API_BASE_URL = "https://api.nexusmods.com"
        cls.REQUEST_TIMEOUT = 10  # seconds
        cls.GAME_DOMAIN = "cyberpunk2077"
        cls.DOWNLOADS_DIR = "./tests/Downloads/"
        cls.DB_DIR = "./tests/db/"

    def setUp(self):
        self.model = Model(
            self.DOWNLOADS_DIR,
            self.DB_DIR,
            self.GAME_DOMAIN,
            self.REQUEST_TIMEOUT,
            self.API_BASE_URL,
        )

    def tearDown(self):
        rmtree(self.DOWNLOADS_DIR)
        rmtree(self.DB_DIR)

    def test_search_wellknown_mod_top_result(self):
        input = "Cyber Engine Tweaks"  # noqa: A001
        expected: dict[str, str] = {
            "name": "Cyber Engine Tweaks",
            "scoped_id": "107",
        }
        actual: SearchResult = self.model.search_mods(input)[0]
        self.assertDictEqual(expected, actual)

    def test_search_lesser_known_mod_top_result(self):
        input = "Immersive Third Person - True First Person Camera - Compatibility Fix"  # noqa: A001 E501
        expected: dict[str, str] = {
            "name": "Immersive Third Person - True First Person Camera - Compatibility Fix",  # noqa: E501
            "scoped_id": "33471",
        }
        actual: SearchResult = self.model.search_mods(input)[0]
        self.assertDictEqual(expected, actual)


if __name__ == "__main__":
    unittest.main()
