from rest_framework import serializers
from .models import Post,Category, Comment, Author

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class PostSerializer(serializers.ModelSerializer):
    total_comments = serializers.SerializerMethodField('get_total_comments')
    like_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'summary', 'content',
                  'category', 'status', 'total_comments', 'like_count', 'author', 'image']

    def get_total_comments(self, post: Post):
        return post.comments.count()


class CreatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'summary', 'content',
                  'category', 'status', 'image']
        read_only_fields = ['status']

    def create(self, validated_data):
        user_id = self.context['user_id']
        return Post.objects.create(author_id=user_id, **validated_data)

class UpdatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'slug', 'summary', 'content']

class AuthorSerializer(serializers.ModelSerializer):
    total_post = serializers.SerializerMethodField('get_total_post')
    user_id = serializers.IntegerField(read_only=True)
    class Meta:
        model = Author
        fields = ['id', 'user_id', 'phone_number',
                  'birth_date', 'membership', 'total_post']

    def get_total_post(self, author: Author):
        return author.posts.count()

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'content', 'parent']

    def create(self, validated_data):
        post_id = self.context['post_id']
        user_id = self.context['user_id']
        return Comment.objects.create(post_id=post_id, user_id=user_id, **validated_data)

