from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate

from .models import *
from .forms import *

# Create your views here.

def register_view(req):

    if req.method == "POST":
        register_form=Register_Form(req.POST)
        if register_form.is_valid():
            register_form.save()
            return redirect("login")

    register_form=Register_Form()

    context={
        'register_form':register_form
    }

    return render(req, "registration.html", context)




def login_view(req):

    if req.method == "POST":
        login_form=LoginForm(req.POST)
        if login_form.is_valid():
            username=login_form.cleaned_data['username']
            password=login_form.cleaned_data['password']

            users=authenticate(req, username=username, password=password)
            if users:
                login(req, users)
                return redirect('dashboard_page')


    login_form=LoginForm()

    context={
        'login_form':login_form
    }


    return render(req, "login.html", context)



def dashboard_page(req):

    return render(req, "dashboard.html")


def Logout(req):
    logout(req)

    return redirect("login")