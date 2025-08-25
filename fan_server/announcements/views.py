from django.shortcuts import render
from rest_framework import viewsets
from .models import Announcement, Response
from .serializers import AnnouncementSerializer, ResponseSerializer
from rest_framework.permissions import IsAuthenticated

class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.all()
    serializer_class = AnnouncementSerializer
    permission_classes = [IsAuthenticated]

class ResponseViewSet(viewsets.ModelViewSet):
    queryset = Response.objects.all()
    serializer_class = ResponseSerializer
    permission_classes = [IsAuthenticated]

def my_responses(request):
    if request.user.is_authenticated:
        responses = Response.objects.filter(user=request.user)
        return render(request, 'my_responses.html', {'responses': responses})
    else:
        return redirect('login')