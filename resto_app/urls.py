
from django.urls import path

from . import views



urlpatterns = [


    # CRUD Plats
    path('plats/', views.liste_plats, name='liste_plats'),
    path('plats/ajouter/', views.ajouter_plat, name='ajouter_plat'),
    path('plats/modifier/<int:id>/', views.modifier_plat, name='modifier_plat'),
    path('plats/supprimer/<int:id>/', views.supprimer_plat, name='supprimer_plat'),

    # CRUD Boissons
    path('boissons/', views.liste_boissons, name='liste_boissons'),
    path('boissons/ajouter/', views.ajouter_boisson, name='ajouter_boisson'),
    path('boissons/modifier/<int:id>/', views.modifier_boisson, name='modifier_boisson'),
    path('boissons/supprimer/<int:id>/', views.supprimer_boisson, name='supprimer_boisson'),

    # Page d’accueil = Menu
    path('', views.menu, name='menu'),
    path('menu/', views.menu, name='menu'),

    # Pages principales
    path('dashboard/', views.dashboard, name='dashboard'),
    path('panier/', views.panier, name='panier'),

    # Authentification
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # mandes
    path('commande_list/', views.commande_list, name='commande_list'),
    path('ajouter_panier/<str:type>/<int:id>/', views.ajouter_panier, name='ajouter_panier'),
    path('panier/valider/', views.valider_commande, name='valider_commande'),
    path('panier/supprimer/<str:type>/<int:id>/', views.supprimer_du_panier, name='supprimer_du_panier'),
    path('panier/modifier/<str:type>/<int:id>/<str:action>/', views.modifier_quantite, name='modifier_quantite'),
    path('edit-profile/', views.edit_profile, name='edit_profile')




]