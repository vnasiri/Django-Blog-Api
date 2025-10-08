from rest_framework import status
import pytest


@pytest.fixture
def getting_author(api_client):
    def wrapper(author):
        return api_client.get(path='/authors/', data=author)
    return wrapper

@pytest.mark.django_db
class TestAuthorPage:
    def test_if_user_is_not_admin_return_403(self, getting_author, authenticate):
        authenticate()

        response = getting_author(author={})

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_if_user_is_admin_return_200(self, getting_author, authenticate):
        authenticate(is_staff=True)

        response = getting_author(author={})

        assert response.status_code == status.HTTP_200_OK