from django.shortcuts import render,HttpResponse, redirect
from app1.models import category,article
from django.contrib.auth.forms import AuthenticationForm
from app1.forms import registerform
from django.contrib import auth
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    context ={
        'Articles':article.objects.filter(status='published', is_trending=True),
        'Not_Trending':article.objects.filter(status='published', is_trending=False)
    }
    return render(request, 'home.html',context)


def category_article(request,cat):
    data = category.objects.get(category_name = cat)
    context = {
        'data': article.objects.filter(category = data.id),
        'name': cat
    }
    return render(request, 'category.html', context)

@login_required(login_url = 'login')
def single_article(request,slug):
    context ={
        'article':article.objects.get(slug=slug)
    }
    return render(request, 'single_article.html', context)

def user_register(request):
    if request.method == 'POST':
        form = registerform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    context ={
        'register_form' : registerform()
    }
    return render(request,'registration.html', context)


def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = auth.authenticate(username = username, password = password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
        else:
            return render(request, 'login.html',{'form':form})
    form = AuthenticationForm()
    return render(request,'login.html',{'form':form})

def user_logout(request):
    auth.logout(request)
    return redirect('home')


