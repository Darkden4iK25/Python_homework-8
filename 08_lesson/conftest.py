"""Фикстуры pytest для API‑тестов."""

import pytest
from api.projects_api import ProjectsAPI
from config import COMPANY_ID

@pytest.fixture
def projects_api():
    """Фикстура для доступа к API проектов."""
    return ProjectsAPI()

@pytest.fixture
def project_data():
    """Базовые данные для создания проекта."""
    return {
        'title': 'Test Project',
        'companyId': COMPANY_ID
    }

@pytest.fixture
def created_project(projects_api, project_data):
    """
    Фикстура создаёт проект перед тестом и удаляет его после.
    Обеспечивает стабильность тестов.
    """
    # Создаём проект
    response = projects_api.create_project(project_data)
    assert response.status_code == 201
    project = response.json()

    yield project

    # Удаляем проект после теста (если он ещё существует)
    try:
        projects_api.delete_project(project['id'])
    except:
        pass