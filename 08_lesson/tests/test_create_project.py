"""Тесты для метода POST /api-v2/projects."""

import pytest

class TestCreateProject:
    """Тесты создания проектов."""

    def test_create_project_positive(self, projects_api, project_data):
        """Позитивный тест: создание проекта с корректными данными."""
        response = projects_api.create_project(project_data)

        assert response.status_code == 201, \
            f"Ожидался статус 201, получен {response.status_code}"

        project = response.json()
        assert 'id' in project
        assert project['title'] == project_data['title']
        assert project['companyId'] == project_data['companyId']

    def test_create_project_missing_required_field(self, projects_api):
        """Негативный тест: создание проекта без обязательных полей."""
        invalid_data = {'title': 'Invalid Project'}  # Отсутствует companyId

        response = projects_api.create_project(invalid_data)

        assert response.status_code in (400, 422), \
            f"Ожидался статус 400/422, получен {response.status_code}"