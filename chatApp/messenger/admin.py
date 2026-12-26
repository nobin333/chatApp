from django.contrib import admin # type: ignore

from messenger.models import User # type: ignore

# Register your models here.
admin.site.register(User)