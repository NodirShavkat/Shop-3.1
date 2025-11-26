from django.shortcuts import render,redirect
from .forms import LoginForm, RegisterForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.http import HttpResponse
from .models import CustomUser


def login_page(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data 
            phone = cd['phone_number']
            email = cd['email']
            password = cd['password']
            
            user = authenticate(
                request=request,
                phone_number = phone,
                email = email,
                password = password
            )
            
            if user is not None:
                if user.is_active:
                    login(request,user)
                    
                    return redirect('app:index')
                
            else:
                messages.add_message(
                    request,
                    messages.ERROR,
                    'Username or password is wrong'
                )
                
            
    else:
        form = LoginForm()
        
    context = {
        'form':form
    }
    return render(request,'user/login.html', context)


def logout_page(request):
    if request.method == 'POST':
        logout(request)
        return redirect('app:index')
    
def register_view(request):
    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data.get("phone_number")
            password = form.cleaned_data.get("password")

            user = CustomUser.objects.create_user(
                phone_number = phone,
                password = password
            )
            login(request, user)
            return redirect('home')
    return render(request, "user/register.html", {"form": form})
    