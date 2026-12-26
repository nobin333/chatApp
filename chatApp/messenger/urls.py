
# from django.contrib import admin # pyright: ignore[reportMissingModuleSource]
from django.urls import path # pyright: ignore[reportMissingModuleSource]
from messenger.views import home, about_page, contact_page, user_data, user_list


urlpatterns = [
    path('', home, name= "home" ), 
    path('about/', about_page , name= "about"),
    path('contact/', contact_page , name= "contact"),
    path('user/', user_list , name= "user"),
    path('userdata/', user_data , name= "userdata"),
]
