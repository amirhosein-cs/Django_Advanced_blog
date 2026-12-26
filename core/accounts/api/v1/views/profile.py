from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from ..serializers import  ProfileSerializer
from django.shortcuts import get_object_or_404
from ....models import Profile

# Create your views here.

class ProfileApiView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    queryset = Profile.objects.all()
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return get_object_or_404(
            self.get_queryset(),
            user=self.request.user
        )