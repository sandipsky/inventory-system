from django.urls import include, path

urlpatterns = [
    path('units/', include('apps.masters.units.urls')),
    path('category/', include('apps.masters.category.urls')),
    path('packings/', include('apps.masters.packings.urls')),
    path('taxtype/', include('apps.masters.taxtype.urls')),
]
