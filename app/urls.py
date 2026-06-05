from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from . import views
from .forms import LoginForm

urlpatterns = [
    path('',views.home_view,name="home"),
    path("register/",views.register_view,name="register"),
    path("login/",LoginView.as_view(template_name="login.html",authentication_form=LoginForm),name="login"),
    path("logout/",LogoutView.as_view(),name="logout"),
    path("recipes_list/",views.recipes_list,name="recipes_list"),
    path("recipe_create/",views.recipe_create,name="recipe_create"),
    path("recipe_detail/<slug:slug>/",views.recipe_detail,name="recipe_detail"),
    path("recipe_edit/<slug:slug>/",views.recipe_edit,name="recipe_edit"),
    path("recipe_delete/<slug:slug>/",views.recipe_delete,name="recipe_delete"),
]