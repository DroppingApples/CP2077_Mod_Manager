import unittest

from model import Model


class TestSearchAndDownload(unittest.TestCase):

    def setUpClass(cls):
        API_BASE_URL = "https://api.nexusmods.com"
        REQUEST_TIMEOUT = 10  # seconds
        GAME_DOMAIN = "cyberpunk2077"
        DOWNLOADS_DIR = "./tests/Downloads/"

        ### "Database"
        DB_DIR = "./tests/db/"
        DB_GAME_INSTALL_PATH = f"{DB_DIR}game_install_path"
        DB_MODS_CSV_PATH = f"{DB_DIR}mod_list.csv"
    def setUp(self):
        

    def tearDown(self):
        pass

    def test_search_wellknown_mod_top_result(self):
        


if __name__ == "__main__":
    unittest.main()
