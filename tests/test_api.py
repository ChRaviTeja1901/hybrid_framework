import pytest

from utils.data_loader import load_api_user_data
from utils.logger import custom_logger


class TestApiCalls:
    log = log = custom_logger()

    def test_get_users(self, setup_api):
        session, api_url = setup_api
        response = session.get(f"{api_url}/api/users")
        assert response.status_code == 200
        assert len(response.json()) > 0
        self.log.info(f"test_get_users: response code: {response.status_code}, data: {response.json()}")

    def test_get_user(self, setup_api):
        session, api_url = setup_api
        response = session.get(f"{api_url}/api/users/1")
        assert response.status_code == 200
        assert len(response.json()) > 0

    def test_post_user(self, setup_api):
        session, api_url = setup_api
        payload = load_api_user_data()
        response = session.post(f"{api_url}/api/users", json=payload)
        assert response.status_code == 201

    def test_update_user(self, setup_api):
        session, api_url = setup_api
        payload = load_api_user_data()
        response = session.put(f"{api_url}/api/users/1", json=payload)
        assert response.status_code == 200

    def test_patch_update_user(self, setup_api):
        session, api_url = setup_api
        payload = load_api_user_data()
        response = session.patch(f"{api_url}/api/users/2", json=payload)
        assert response.status_code == 200

    def test_delete_user(self, setup_api):
        session, api_url = setup_api
        response = session.delete(f"{api_url}/api/users/2")
        assert response.status_code == 204
