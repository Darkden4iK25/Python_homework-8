"""Модуль для работы с API проектов Yougile."""

import requests
from config import BASE_URL, API_PREFIX, HEADERS


class ProjectsAPI:
    """Клиент для работы с проектами через API Yougile."""

    def __init__(self):
        self.base_url = BASE_URL
        self.api_prefix = API_PREFIX

    def _url(self, endpoint):
        """Формирует полный URL для API‑запроса."""
        return f"{self.base_url}{self.api_prefix}{endpoint}"

    def create_project(self, project_data):
        """
        Создаёт новый проект.

        Args:
            project_data (dict): данные проекта

        Returns:
            requests.Response: ответ API
        """
        url = self._url('/projects')
        return requests.post(url, json=project_data, headers=HEADERS)

    def update_project(self, project_id, project_data):
        """
        Обновляет проект.

        Args:
            project_id (str): ID проекта
            project_data (dict): новые данные проекта

        Returns:
            requests.Response: ответ API
        """
        url = self._url(f'/projects/{project_id}')
        return requests.put(url, json=project_data, headers=HEADERS)

    def get_project(self, project_id):
        """
        Получает информацию о проекте.

        Args:
            project_id (str): ID проекта

        Returns:
            requests.Response: ответ API
        """
        url = self._url(f'/projects/{project_id}')
        return requests.get(url, headers=HEADERS)