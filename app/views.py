from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.urls.base import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from unidecode import unidecode
from . import models
from django.views.generic import CreateView,UpdateView,DeleteView
from . import forms
from .forms import RegisterForm,LoginForm

User=get_user_model()
# Create your views here.

def home(request):
    return render(request, 'home.html')

def user_list(request):
    user=User.objects.all()
    return render(request, 'user_list.html', {'user': user})

def user_detail(request,slug):
    user=get_object_or_404(User,slug=slug)
    return render(request, 'user_detail.html', {'user':user})

class UserUpdate(UpdateView):
    model=models.CustomUser
    template_name = 'user_update.html'
    form_class=forms.UserForm
    context_object_name = 'form'
    slug_field='slug'
    slug_url_kwarg='slug'
    success_url=reverse_lazy('user_list')

class UserDelete(DeleteView):
    model = models.CustomUser
    template_name = 'user_delete.html'
    context_object_name = 'user'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('user_list')
    
class UserCreate(CreateView):
    model=models.CustomUser
    template_name='user_create.html'
    form_class=forms.UserForm
    success_url=reverse_lazy('user_list')
    

def register_view(request):

    if request.method == "POST":

        form = RegisterForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = RegisterForm()

    return render(request,"register.html",{"form": form})

def login_view(request):

    if request.method == "POST":

        form = LoginForm(request,data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request,user)

            return redirect("post_list")

    else:
        form = LoginForm()

    return render(request,"login.html",{"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")

