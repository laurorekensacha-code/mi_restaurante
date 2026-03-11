from django.contrib import admin
from .models import Plat, Boisson, Commande,Profile

# Register your models here.

@admin.register(Plat)
class PlatAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'description', 'image')
    search_fields = ('nom',)

@admin.register(Boisson)
class BoissonAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prix', 'description','image')
    search_fields = ('nom',)

@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'total', 'date')
    list_filter = ('date',)

  
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'image')
    search_fields = ('user__username',)  
