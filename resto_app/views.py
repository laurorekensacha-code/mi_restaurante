from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Plat, Boisson, Commande
from django.contrib.auth import login,logout,authenticate
from .forms import PlatForm, BoissonForm, RegisterForm, ProfileForm




# Create your views here.




@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'edit_profile.html', {'form': form})  



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if 'panier' in request.session and (request.session['panier']['plats'] or request.session['panier']['boissons']):
                return redirect('panier')
            return redirect('menu')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})



# --- Panier ---
@login_required
def ajouter_panier(request, type, id):
    panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
    if type == 'plat':
        panier['plats'][id] = panier['plats'].get(id, 0) + 1
    elif type == 'boisson':
        panier['boissons'][id] = panier['boissons'].get(id, 0) + 1
    request.session['panier'] = panier
    return redirect('panier')


def modifier_quantite(request, type, id, action):
    panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
    id_str = str(id)

    if type == 'plat':
        if id_str in panier['plats']:
            if action == 'plus':
                panier['plats'][id_str] += 1
            elif action == 'moins':
                panier['plats'][id_str] -= 1
                if panier['plats'][id_str] <= 0:
                    del panier['plats'][id_str]

    elif type == 'boisson':
        if id_str in panier['boissons']:
            if action == 'plus':
                panier['boissons'][id_str] += 1
            elif action == 'moins':
                panier['boissons'][id_str] -= 1
                if panier['boissons'][id_str] <= 0:
                    del panier['boissons'][id_str]

    request.session['panier'] = panier
    return redirect('panier')



def supprimer_du_panier(request, id):
    panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
    id_str = str(id)

    # Supprimer si présent
    panier['plats'].pop(id_str, None)
    panier['boissons'].pop(id_str, None)

    request.session['panier'] = panier
    return redirect('panier')


@login_required
def panier(request):
    panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
    plats = []
    boissons = []
    total = 0

    # Récupérer les plats avec quantités
    for id, quantite in panier['plats'].items():
        plat = Plat.objects.get(id=id)
        plats.append({'objet': plat, 'quantite': quantite})
        total += plat.prix * quantite

    # Récupérer les boissons avec quantités
    for id, quantite in panier['boissons'].items():
        boisson = Boisson.objects.get(id=id)
        boissons.append({'objet': boisson, 'quantite': quantite})
        total += boisson.prix * quantite

    return render(request, 'panier.html', {
        'plats': plats,
        'boissons': boissons,
        'total': total,
        'panier': panier
    })

@login_required
def valider_commande(request):
    panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
    total = 0

    # Créer la commande
    commande = Commande.objects.create(client=request.user, total=0)

    # Ajouter les plats
    for id, quantite in panier['plats'].items():
        plat = Plat.objects.get(id=id)
        for _ in range(quantite):
            commande.plats.add(plat)
        total += plat.prix * quantite

    # Ajouter les boissons
    for id, quantite in panier['boissons'].items():
        boisson = Boisson.objects.get(id=id)
        for _ in range(quantite):
            commande.boissons.add(boisson)
        total += boisson.prix * quantite

    # Mettre à jour le total
    commande.total = total
    commande.save()

    # Vider le panier
    request.session['panier'] = {'plats': {}, 'boissons': {}}
    return redirect('dashboard')



# --- CRUD PLAT ---
@login_required
def liste_plats(request):
    plats = Plat.objects.all()
    return render(request, 'plats/liste.html', {'plats': plats})

@login_required
def ajouter_plat(request):
    if request.method == 'POST':
        form = PlatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_plats')
    else:
        form = PlatForm()
    return render(request, 'plats/form.html', {'form': form})

@login_required
def modifier_plat(request, id):
    plat = get_object_or_404(Plat, id=id)
    if request.method == 'POST':
        form = PlatForm(request.POST, request.FILES, instance=plat)
        if form.is_valid():
            form.save()
            return redirect('liste_plats')
    else:
        form = PlatForm(instance=plat)
    return render(request, 'plats/form.html', {'form': form})

@login_required
def supprimer_plat(request, id):
    plat = get_object_or_404(Plat, id=id)
    plat.delete()
    return redirect('liste_plats')

# --- CRUD BOISSON ---
@login_required
def liste_boissons(request):
    boissons = Boisson.objects.all()
    return render(request, 'boissons/liste.html', {'boissons': boissons})

@login_required
def ajouter_boisson(request):
    if request.method == 'POST':
        form = BoissonForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_boissons')
    else:
        form = BoissonForm()
    return render(request, 'boissons/form.html', {'form': form})

@login_required
def modifier_boisson(request, id):
    boisson = get_object_or_404(Boisson, id=id)
    if request.method == 'POST':
        form = BoissonForm(request.POST, request.FILES, instance=boisson)
        if form.is_valid():
            form.save()
            return redirect('liste_boissons')
    else:
        form = BoissonForm(instance=boisson)
    return render(request, 'boissons/form.html', {'form': form})

@login_required
def supprimer_boisson(request, id):
    boisson = get_object_or_404(Boisson, id=id)
    boisson.delete()
    return redirect('liste_boissons')

# --- Commandes (optionnel CRUD simplifié) ---
@login_required
def commande_list(request):
    commandes = Commande.objects.filter(client=request.user)
    return render(request, 'commande_list.html', {'commandes': commandes})

def menu(request):
    plats = Plat.objects.all()
    boissons = Boisson.objects.all()
    return render(request, 'menu.html', {'plats': plats, 'boissons': boissons})


@login_required
def dashboard(request):
    # Récupérer uniquement les commandes de l'utilisateur connecté
    commandes = Commande.objects.filter(client=request.user).order_by('-date')
    return render(request, 'dashboard.html', {'commandes': commandes})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            panier = request.session.get('panier', {'plats': {}, 'boissons': {}})
            if panier['plats'] or panier['boissons']:
                return redirect('panier')
            return redirect('dashboard')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('menu')



@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')  # redirige vers le tableau de bord
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'edit_profile.html', {'form': form})

