from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def register(request):
    User.objects.create_user(username="testuser", password="12345")
    return redirect("/accounts/login/")
