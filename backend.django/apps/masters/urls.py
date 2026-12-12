from django.urls import include, path

urlpatterns = [
    path('units/', include('apps.masters.units.urls')),
    # Uncomment each one once that app has its own urls.py
    # path('category/', include('apps.masters.category.urls')),
    # path('packings/', include('apps.masters.packings.urls')),
    # path('taxtype/', include('apps.masters.taxtype.urls')),
]
