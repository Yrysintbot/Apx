from django.shortcuts import render
from rest_framework import generics
from .serializer import NewsSerializer  # исправлено: serializers (множественное число)
from .models import News

class NewsListCreateAPIView(generics.ListCreateAPIView):  # исправлено: News вместо New
    serializer_class = NewsSerializer
    queryset = News.objects.filter(is_archived=False)

class NewsDetailAPIView(generics.RetrieveUpdateDestroyAPIView):  # исправлено: News вместо New
    serializer_class = NewsSerializer
    queryset = News.objects.all()