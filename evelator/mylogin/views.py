from django.shortcuts import render, redirect
from .forms import SignUpForm,LoginForm

from django.contrib.auth.decorators import login_required
# Authentication models and functions
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate, login, logout


def homepage(request):
    
    return render(request, 'mylogin/index.html')

def register(request):

    form = SignUpForm()

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('my_login')

    context = {'registerform': form}


    return render(request, 'mylogin/register.html', context=context)

def my_login(request):

    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')


            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request, user)
                return redirect('dashboard')
            
    context = {'loginform': form}
  
    return render(request, 'mylogin/login.html', context=context)

@login_required(login_url='my_login')
def dashboard(request):
    return render(request, 'mylogin/dashboard.html')


def user_logout(request):
    auth.logout(request)
    return redirect('')

# Create your views here.
