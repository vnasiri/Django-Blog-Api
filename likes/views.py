from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import LikedItem
from .serializers import LikedItemSerializer

class LikedItemViewSet(viewsets.ModelViewSet):
    queryset = LikedItem.objects.all()
    serializer_class = LikedItemSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    

