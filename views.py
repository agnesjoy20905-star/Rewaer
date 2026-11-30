
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Clothing, Favourite


def home(request):
    return render(request, 'index.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def dashboard(request):
    clothes = Clothing.objects.filter(user=request.user)

    context = {
        'total_clothes': clothes.count(),
        'total_favourites': Favourite.objects.filter(user=request.user).count(),
    }

    return render(request, 'dashboard.html', context)


@login_required
def wardrobe(request):
    clothes = Clothing.objects.filter(user=request.user)
    return render(request, 'wardrobe.html', {'clothes': clothes})


@login_required
def add_clothing(request):
    if request.method == 'POST':
        Clothing.objects.create(
            user=request.user,
            name=request.POST.get('name'),
            category=request.POST.get('category'),
            color=request.POST.get('color'),
            occasion=request.POST.get('occasion'),
            image=request.FILES.get('image')
        )
        return redirect('wardrobe')

    return render(request, 'add-clothing.html')


@login_required
def delete_clothing(request, clothing_id):
    clothing = get_object_or_404(
        Clothing,
        id=clothing_id,
        user=request.user
    )

    if request.method == 'POST':
        clothing.delete()

    return redirect('wardrobe')
