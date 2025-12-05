from django.shortcuts import render
from django.contrib.auth import logout
from django.shortcuts import redirect


def signin(request):
    return redirect('social:begin', backend = 'google-oauth2')



def logout_view(request):
    logout(request)
    return redirect('/')

def home(request):
    return render(request, 'home.html')

# Create your views here.
