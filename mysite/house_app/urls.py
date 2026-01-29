from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserProfileListAPIView, UserProfileDetailAPIView, PropertyListAPIView,
    PropertyDetailAPIView, PropertyViewSet,
    ReviewViewSet, RegisterView, LoginView, LogoutView
)

router = DefaultRouter()
router.register(r'property', PropertyViewSet, basename='property')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
    path('users/', UserProfileListAPIView.as_view(), name='user-list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),
    path('property/', PropertyListAPIView.as_view(), name='property-list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property-detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='Login'),
    path('logout/',LogoutView.as_view(), name='logout')
]
