from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse
from django.contrib import auth
from django.contrib.auth.models import User
from .models import Category, CategoryItem


# Create your views here.
def index(request):
    categories = Category.objects.all()
    context = {
         "categories": categories
    }
    return render(request, 'index.html',context)


def details(request, slug):
    category = get_object_or_404(Category, slug=slug)
    categories = CategoryItem.objects.filter(category=category)

    if request.method == 'POST':
        selected_id = request.POST.get("category_item_id")
        print(selected_id)
        item = CategoryItem.objects.get(id=selected_id)
        item.total_vote += 1

        item_category = item.category
        item_category.total_vote += 1

        item.voters.add(request.user)
        item_category.voters.add(request.user)

        

        item.save()
        item_category.save()

        return redirect('results', slug=category.slug)

    context = {
        "category":category,
        "categories":categories
    }
    return render(request, 'details.html',context)


def results(request, slug):
    category = get_object_or_404(Category, slug=slug)
    items = CategoryItem.objects.filter(category = category)
    context = {
       "category": category,
       "items": items
    }
    return render(request, 'results.html',context)


def signin(request):
    context = {}
    return render(request, 'signin.html',context)


def signup(request):
    context = {}
    return render(request, 'signup.html',context)

def signout(request):
    context = {}
    return render(request, 'signout.html',context)

