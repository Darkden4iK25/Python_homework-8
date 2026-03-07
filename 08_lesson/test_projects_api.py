import pytest
import uuid



class TestProjectsAPI:
    @pytest.mark.positive
    def test_create_project_positive(self, api_client, project_data):
        response = api_client.create_project(project_data)
        assert response.status_code == 201, (
            f"Expected 201, got {response.status_code}"
        )
        json_response = response.json()
        assert "id" in json_response

    @pytest.mark.negative
    def test_create_project_negative(self, api_client):
        """Негативный тест: создание проекта с некорректными данными."""
        invalid_data = {"title": ""}  # Пустое обязательное поле
        response = api_client.create_project(invalid_data)
        assert response.status_code in [400, 422], (
            f"Expected 400/422, got {response.status_code}"
        )

    @pytest.mark.positive
    def test_get_project_positive(self, api_client, project_data):
        """Позитивный тест: получение проекта по ID."""
        # Сначала создаём проект
        create_response = api_client.create_project(project_data)
        assert create_response.status_code == 201
        project_id = create_response.json()["id"]

        # Затем получаем его
        get_response = api_client.get_project(project_id)
        assert get_response.status_code == 200
        json_response = get_response.json()
        assert json_response["id"] == project_id

    @pytest.mark.negative
    def test_get_project_negative(self, api_client):
        """Негативный тест: получение несуществующего проекта."""
        non_existent_id = f"project_{str(uuid.uuid4())}"
        response = api_client.get_project(non_existent_id)
        assert response.status_code == 404, (
            f"Expected 404, got {response.status_code}"
        )

    @pytest.mark.positive
    def test_update_project_positive(
        self, api_client, project_data, updated_project_data
    ):
        create_response = api_client.create_project(project_data)
        assert create_response.status_code == 201
        project_id = create_response.json()["id"]

        update_response = api_client.update_project(
            project_id, updated_project_data
        )
        assert update_response.status_code == 200

        get_response = api_client.get_project(project_id)
        assert get_response.status_code == 200

    @pytest.mark.negative
    def test_update_project_negative(self, api_client):
        """Негативный тест: обновление несуществующего проекта."""
        non_existent_id = f"project_{str(uuid.uuid4())}"
        invalid_data = {"title": "Invalid Update"}
        response = api_client.update_project(non_existent_id, invalid_data)
        assert response.status_code == 404, (
            f"Expected 404, got {response.status_code}"
        )
