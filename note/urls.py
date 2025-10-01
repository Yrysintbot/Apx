from django.urls import path
from . import views

urlpatterns = [
    path('notes/', views.ListNoteAPIView.as_view(), name='note-list'),
    path('notes/<int:note_id>/', views.DetailNoteAPIView.as_view(), name='note-detail'),
]