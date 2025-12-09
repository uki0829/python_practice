'''define URL patterns for the accounts program'''

from django.urls import path, include

app_name = 'accounts'
urlpatterns = [
    # Default identification URLS
    path('', include('django.contrib.auth.urls')),
]