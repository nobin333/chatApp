
# from django.contrib import admin # pyright: ignore[reportMissingModuleSource]
from django.urls import path # pyright: ignore[reportMissingModuleSource]
from messenger.views import home, about_page, contact_page, user_data, user_data_delete, user_data_update, user_list


urlpatterns = [
    path('', home, name= "home" ), 
    path('about/', about_page , name= "about"),
    path('contact/', contact_page , name= "contact"),
    path('user/', user_list , name= "user"),
    path('userdata/', user_data , name= "userdata"),
    path('userdataupdate/<int:pk>', user_data_update , name= "userdataupdate"),
    path('userdatadelete/<int:pk>', user_data_delete , name= "userdatadelete"),
]
