from django.shortcuts import get_object_or_404
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from .models import Tag, TaggedItem
from .serializers import TagSerializer, TaggedItemSerializer

class TagViewSet(ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def get_serializer_context(self):
        return {'request': self.request}


    def destroy(self, request, *args, **kwargs):
        if TaggedItem.objects.filter(tag_id=kwargs['pk']).count() > 0:
            return Response({'error: tag cannot be deleted because is related with an items.'})
        return super().destroy(request, *args, **kwargs)            

class TaggedItemViewSet(ModelViewSet):
    queryset = TaggedItem.objects.all()
    serializer_class = TaggedItemSerializer

    def get_serializer_context(self):
        return {'request': self.request}
