from django.db import models
from django.contrib.auth.models import User
from blog.models import Categories

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    image = models.ImageField(default='profile_pic.jpg',upload_to='profile_pic')
    bio = models.TextField(max_length=100, null=True)
    about = models.ForeignKey(Categories,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return self.user.username