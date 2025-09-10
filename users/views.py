from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def home_view(request):
    return render(request, 'users/home.html')

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        # cek apakah user sudah ada
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username sudah terdaftar!")
            return redirect('register')

        # buat user baru
        user = User.objects.create_user(username=username, password=password, email=email)
        user.save()
        messages.success(request, "Registrasi berhasil! Silakan login.")
        return redirect('login')

    return render(request, 'users/register.html')


def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username_or_email')
        password = request.POST.get('password')

        # cek apakah input berupa email atau username
        try:
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username
        except User.DoesNotExist:
            username = username_or_email  # fallback ke username biasa

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'users/login.html', {
                'error': 'Username/email atau password salah.'
            })

    return render(request, 'users/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def store_view(request):
    return render(request, 'users/store.html' )
