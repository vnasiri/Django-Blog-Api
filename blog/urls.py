from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter
from . import views

router = DefaultRouter()

router.register('categories', views.CategoryViewSet, basename='categories')
router.register('posts', views.PostViewSet, basename='posts')
router.register('authors', views.AuthorViewSet, basename='authors')

post_router = NestedDefaultRouter(router, 'posts', lookup='post')
post_router.register('comments', views.CommentViewSet,
                     basename='post-comments')

# urlpatterns = router.urls + post_router.urls
urlpatterns = [
    path('', include(router.urls)),
    path('', include(post_router.urls)),
]

