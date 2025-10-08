from rest_framework import status
import pytest
from model_bakery import baker
from blog.models import Category

@pytest.fixture
def create_category(api_client):
    def wrapper(category):
        return api_client.post(path='/categories/', data=category)
    return wrapper


@pytest.mark.django_db
class TestCreateCollection:
    def test_if_user_is_not_admin_return_403(self, create_category, authenticate):
        authenticate()

        response = create_category(category={})

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_if_data_is_valid_return_201(self, create_category, authenticate):
        authenticate(is_staff=True)

        response = create_category(category={'name': 'aaa','slug': 'aaa'}) 

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['id'] > 0

    def test_if_data_is_invalid_return_400(self, create_category, authenticate):
        authenticate(is_staff=True)

        response = create_category(category={'name': ''})

        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestRetrieveCategory:

    def test_if_category_exists_return_200(self, api_client):
        category = baker.make(Category)
        
        response = api_client.get(f'/categories/{category.id}/')

        assert response.status_code == status.HTTP_200_OK
        assert response.data == {
            'id': category.id,
            'name': category.name,
            'slug': category.slug
        }
