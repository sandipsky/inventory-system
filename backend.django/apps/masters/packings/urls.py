from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PackingViewSet

router = DefaultRouter()

router.register('', PackingViewSet, basename='packings')

urlpatterns = [
    path('', include(router.urls)),
]
