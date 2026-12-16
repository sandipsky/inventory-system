from django.urls import include, path

urlpatterns = [
    path('accounts/', include('apps.accounting.account.urls')),
]
