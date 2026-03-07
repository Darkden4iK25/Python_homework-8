import requests

class YougileAPIClient:
    def __init__(self, base_url="https://app.yougile.com/api-v2"):
        self.base_url = base_url
        self.session = requests.Session()
        # В реальном проекте токен нужно брать из переменных окружения
        self.session.headers.update({
            "Content-Type": "application/json",
            "Authorization": "Bearer bpUgJHcJL0Pz22BjYLMipC3BQwwMn8mbphcT1Mz8+iuumR+H8aaPUOAJXSPNhqFj"  # Замените на реальный токен
        })

    def create_project(self, data):
        """Позитивный POST /api-v2/projects"""
        url = f"{self.base_url}/projects"
        response = self.session.post(url, json=data)
        return response

    def update_project(self, project_id, data):
        """PUT /api-v2/projects/{id}"""
        url = f"{self.base_url}/projects/{project_id}"
        response = self.session.put(url, json=data)
        return response

    def get_project(self, project_id):
        """GET /api-v2/projects/{id}"""
        url = f"{self.base_url}/projects/{project_id}"
        response = self.session.get(url)
        return response
