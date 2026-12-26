
from django.contrib import admin # pyright: ignore[reportMissingModuleSource]
from django.urls import path, include # pyright: ignore[reportMissingModuleSource]



urlpatterns = [
    path('admin/', admin.site.urls),
   path('', include("messenger.urls")), 
    # path('', include("accounts.urls")),
    
]
