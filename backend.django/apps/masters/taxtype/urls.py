from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaxTypeViewSet

router = DefaultRouter()

router.register('', TaxTypeViewSet, basename='taxtype')

urlpatterns = [
    path('', include(router.urls)),
]
