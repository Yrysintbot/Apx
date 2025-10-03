from django.urls import path
from . import views

urlpatterns = [
    path('contacts/', views.ContactListCreateAPIView.as_view(), name='contact-list'),
    path('contacts/<int:pk>/', views.ContactRetrieveUpdateDestroyAPIView.as_view(), name='contact-detail'),
]