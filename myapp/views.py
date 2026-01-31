from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
import secrets
import string
from .forms import PasswordForm

# Create your views here.

def generator(request):
    Password = None
    if request.method == 'POST':
        form = PasswordForm(request.POST)

        if form.is_valid():

            l = form.cleaned_data['lenth']
            char = (string.ascii_letters + string.digits + string.punctuation)
            Password = ''.join(secrets.choice(char) for _ in range(l))
    else:
        form = PasswordForm()
    return render(request, 'generator.html', {'form':form, 'Password':Password})