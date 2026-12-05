
# from django.contrib import admin # pyright: ignore[reportMissingModuleSource]
from django.urls import path # pyright: ignore[reportMissingModuleSource]
from messenger.views import home, contact_page 


urlpatterns = [
    path('', home),
    path('contact/', contact_page ),
]
