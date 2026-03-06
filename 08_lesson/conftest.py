import pytest
from api_client import YougileAPIClient

@pytest.fixture
def api_client():
    """Фикстура для создания клиента API"""
    return YougileAPIClient()

@pytest.fixture
def project_data():
    """Данные для создания проекта"""
    return {
        "title": "Test Project",
        "description": "Test description"
    }

@pytest.fixture
def updated_project_data():
    """Данные для обновления проекта"""
    return {
        "title": "Updated Test Project",
        "description": "Updated description"
    }
