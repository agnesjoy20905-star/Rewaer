```python
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Clothing, Favourite


# HOME PAGE
def home(request):
    return render(request, 'index.html')


# USER LOGIN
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

        messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


# USER LOGOUT
@login_required
def user_logout(request):
    logout(request)
    return redirect('home')


# DASHBOARD
@login_required
def dashboard(request):
    clothes = Clothing.objects.filter(user=request.user)

    context = {
        'total_clothes': clothes.count(),
        'total_favourites': Favourite.objects.filter(
            user=request.user
        ).count(),
        'clothes': clothes,
    }

    return render(request, 'dashboard.html', context)


# WARDROBE
@login_required
def wardrobe(request):
    clothes = Clothing.objects.filter(user=request.user)

    context = {
        'clothes': clothes,
    }

    return render(request, 'wardrob.html', context)


# ADD CLOTHING
@login_required
def add_clothing(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        category = request.POST.get('category')
        color = request.POST.get('color')
        occasion = request.POST.get('occasion')
        image = request.FILES.get('image')

        if not name or not category:
            messages.error(
                request,
                'Please enter clothing name and category.'
            )
            return render(request, 'add_clothing.html')

        Clothing.objects.create(
            user=request.user,
            name=name,
            category=category,
            color=color,
            occasion=occasion,
            image=image
        )

        messages.success(
            request,
            'Clothing added successfully!'
        )

        return redirect('wardrobe')

    return render(request, 'add_clothing.html')


# DELETE CLOTHING
@login_required
def delete_clothing(request, clothing_id):

    if request.method == 'POST':
        clothing = get_object_or_404(
            Clothing,
            id=clothing_id,
            user=request.user
        )

        clothing.delete()

        messages.success(
            request,
            'Clothing deleted successfully!'
        )

    return redirect('wardrobe')
```
