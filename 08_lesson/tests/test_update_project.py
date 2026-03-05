"""Тесты для метода PUT /api-v2/projects/{id}."""

import pytest

class TestUpdateProject:
    """Тесты обновления проектов."""

    def test_update_project_positive(self, projects_api, created_project):
        """Позитивный тест: обновление проекта с корректными данными."""
        update_data = {'title': 'Updated Project Title'}
        response = projects_api.update_project(created_project['id'], update_data)

        assert response.status_code == 200, \
            f"Ожидался статус 200, получен {response.status_code}"

        updated_project = response.json()
        assert updated_project['title'] == update_data['title']

    def test_update_project_nonexistent_id(self, projects_api):
        """Негативный тест: обновление проекта с несуществующим ID."""
        nonexistent_id = 'nonexistent-project-id'
        update_data = {'title': 'Should Not Update'}

        response = projects_api.update_project(nonexistent_id, update_data)

        assert response.status_code == 404, \
            f"Ожидался статус 404, получен {response.status_code}"