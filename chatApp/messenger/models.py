from django.db import models # type: ignore

# Create your models here.
class User (models.Model):
    username= models.CharField(50)
    location= models.CharField(50)
    age= models.IntegerField()

    def __str__(self):
        return f"{self.username} {self.location} {self.age}"
