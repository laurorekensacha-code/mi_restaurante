from django.db import models
from django.contrib.auth.models import User

# Create your models here.

def plat_photo_path(instance, filename):
     return f'resto/{instance.id}/{filename}'

def boisson_photo_path(instance, filename):
     return f'resto/{instance.id}/{filename}'

def user_photo_path(instance, filename):
    return f'users/{instance.user.id}/{filename}'

class Plat(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to=plat_photo_path, null=True, blank=True  )

    def __str__(self):
        return self.nom

class Boisson(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to=boisson_photo_path, blank=True, null=True, )

    def __str__(self):
        return self.nom

class Commande(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE)
    plats = models.ManyToManyField(Plat, blank=True)
    boissons = models.ManyToManyField(Boisson, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def __str__(self):
        return f"Commande {self.id} - {self.client.username}"
    

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to=user_photo_path, default='default.jpg', blank=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    

