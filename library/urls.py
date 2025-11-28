from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BookAPIView.as_view(), name='books'),
    path('books/<int:pk>/', views.BookReadAPIView.as_view(), name='book-detail'),
]