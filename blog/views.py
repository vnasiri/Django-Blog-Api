from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_cookie
import logging
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.permissions import IsAdminUser, IsAuthenticatedOrReadOnly, IsAuthenticated, SAFE_METHODS
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.throttling import ScopedRateThrottle
from .filters import PostFilter
from .models import Post, Category, Comment, Author
from .paginations import DefaultPagination
from .permissions import IsAuthorOrReadOnly, IsAdminOrIsAuthenticated
from .serializer import CreatePostSerializer, CategorySerializer, AuthorSerializer, CommentSerializer, PostSerializer, UpdatePostSerializer

logger = logging.getLogger(__name__) 

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    permission_classes = [IsAdminOrIsAuthenticated]
    serializer_class = CategorySerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'category'


class PostViewSet(ModelViewSet): 
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PostFilter
    ordering_fields = ['title']
    pagination_class = DefaultPagination
    permission_classes = [IsAuthorOrReadOnly, IsAuthenticatedOrReadOnly]
    queryset = Post.objects.prefetch_related('comments').select_related('category','author').all()
    search_fields = ['title', 'author__user__username']
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'posts'
    
    def get_serializer_context(self):
        return {
            'user_id': self.request.user.id,
        }
    
    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return PostSerializer
        elif self.request.method in ['PUT', 'PATCH']:
            return UpdatePostSerializer
        else:
            return CreatePostSerializer

    @method_decorator(cache_page(60 * 60 * 2))
    @method_decorator(vary_on_cookie)
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @method_decorator(cache_page(60 * 60 * 2))
    @method_decorator(vary_on_cookie)
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)


class AuthorViewSet(ModelViewSet):
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    queryset = Author.objects.select_related('user').prefetch_related('posts').all()
    serializer_class = AuthorSerializer
    ordering_fields = ['id']
    permission_classes = [IsAdminUser]
    pagination_class = DefaultPagination

    @action(detail=False, methods=['GET', 'PUT', 'PATCH'], permission_classes=[IsAuthenticated])
    def dashboard(self, request):
        author = get_object_or_404(Author, user_id=request.user.id)
        if request.method == 'GET':
            serializer = AuthorSerializer(author)
            return Response(serializer.data)
        elif request.method in ['PUT', 'PATCH']:
            serializer = AuthorSerializer(author, request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)
        

class CommentViewSet(ListModelMixin,
                     CreateModelMixin,
                     GenericViewSet):
    serializer_class = CommentSerializer

    def get_serializer_context(self):
        return {
            'post_id': self.kwargs['post_pk'],
            'user_id': self.request.user.id
        }
    
    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs['post_pk'])

    def get_permissions(self):
        if self.request.method in SAFE_METHODS:
            return [IsAuthenticatedOrReadOnly()]
        elif self.request.method == 'POST':
            return [IsAuthenticated()]
        return [IsAdminUser()]