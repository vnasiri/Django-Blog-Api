import pytest
from model_bakery import baker
from rest_framework import status

@pytest.fixture
def creating_post(api_client):
    def wrapper(post):
        return api_client.post(path='/posts/', data=post)
    return wrapper


@pytest.mark.django_db
class TestCreatePost:
    def test_if_user_is_anonymous_return_401(self, creating_post):
        response = creating_post(post={'title': 'aaa'})

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_if_data_is_invalid_return_400(self, creating_post, authenticate):
        authenticate()

        response = creating_post(post={'title': ''})

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['title'] is not None