"""Тесты для метода GET /api-v2/projects/{id}."""

import pytest

class TestGetProject:
    """Тесты получения информации о проектах."""

    def test_get_project_positive(self, projects_api, created_project):
        """Позитивный тест: получение проекта по корректному ID."""
        response = projects_api.get_project(created_project['id'])

        assert response.status_code == 200, \
            f"Ожидался статус 200, получен {response.status_code}"

        project = response.json()
        assert project['id'] == created_project['id']
        assert project['title'] == created_project['title']

    def test_get_project_nonexistent_id(self, projects_api):
        """Негативный тест: получение проекта с несуществующим ID."""
        nonexistent_id = 'nonexistent-project-id'

        response = projects_api.get_project(nonexistent_id)

        assert response.status_code == 404, \
            f"Ожидался статус 404, получен {response.status_code}"