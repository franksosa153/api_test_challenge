# conftest.py

import pytest
from pages.import_api import ImportAPI

BASE_URL = "https://api.test.worldsys.ar"
TOKEN = "Bearer xxx"

@pytest.fixture
def api_client():
    return ImportAPI(BASE_URL, TOKEN)
