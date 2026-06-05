from django.shortcuts import render,redirect,get_object_or_404
from .forms import RegisterForm
from django.contrib.auth import get_user_model,login
from django.contrib.auth.decorators import login_required
from .models import UserRecipe
from .forms import UserRecipeForm
from django.db.models import Q

User=get_user_model

# Create your views here.
def home_view(request):
    return render(request,'home.html',{'user':request.user})

def register_view(request):
    form=RegisterForm()
    if request.POST:
        form=RegisterForm(request.POST,request.FILES)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('home')
    return render(request,'register.html',context={'form':form})

def recipes_list(request):
    recipes=UserRecipe.objects.prefetch_related('categories','ingredients').select_related('author').all()
    recipes_filter = UserRecipe.objects.prefetch_related('categories','ingredients').select_related('author').filter(
        Q(ingredients__name="Tomato") |
        Q(categories__slug="dinner") |   
        Q(cook_time=30)
    ).distinct()
    return render(request,'recipes_list.html',{'recipes':recipes,'recipes_filter':recipes_filter})

def recipe_detail(request,slug):
    recipe=UserRecipe.objects.prefetch_related('categories','ingredients').select_related('author').get(slug=slug)
    return render(request,'recipe_detail.html',{'recipe':recipe})

@login_required
def recipe_create(request):
    form=UserRecipeForm()
    if request.POST:
        form=UserRecipeForm(request.POST,request.FILES)
        if form.is_valid():
            recipe=form.save(commit=False)
            recipe.author=request.user
            recipe.save()

            form.save_m2m()

            return redirect('recipe_detail',slug=recipe.slug)
    return render(request,'recipe_create.html',{'form':form})


@login_required
def recipe_edit(request,slug):
    recipe=get_object_or_404(UserRecipe,slug=slug)
    if recipe.author != request.user:
        return redirect('recipe_detail',slug=slug)
    
    form=UserRecipeForm(instance=recipe)

    if request.POST:
        form=UserRecipeForm(request.POST,request.FILES,instance=recipe)
        if form.is_valid():
            return redirect('recipe_detail',slug=recipe.slug)
    return render(request,'recipe_edit.html',{'form':form})

@login_required
def recipe_delete(request,slug):
    recipe=get_object_or_404(UserRecipe,slug=slug)
    if recipe.author != request.user:
        return redirect('recipe_detail',slug=slug)
    
    if request.POST:
        recipe.delete()
        return redirect('recipes_list')
    return render(request,'recipe_delete.html',{'post':recipe})