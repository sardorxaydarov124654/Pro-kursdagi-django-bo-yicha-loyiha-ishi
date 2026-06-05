from django import forms
from django.contrib.auth.forms import (UserCreationForm,AuthenticationForm)

from .models import Category, CustomUser, Ingredient, UserRecipe

class RegisterForm(UserCreationForm):
    class Meta:
        model=CustomUser
        fields=['first_name','last_name','email','phone_number','avatar']

class LoginForm(AuthenticationForm):
    username=forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'placeholder':'Email'
            }
        )
    )

class UserRecipeForm(forms.ModelForm):

    categories=forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class':'tag-checkbox'})
    )

    ingredients=forms.ModelMultipleChoiceField(
        queryset=Ingredient.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class':'tag-checkbox'})
    )

    title=forms.CharField(max_length=200,widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Recept sarlavhasi...'}))
    description=forms.CharField(widget=forms.Textarea(attrs={'class':'form-input','placeholder':'Recept mazmuni...','rows':8}))
    image=forms.ImageField(required=False,widget=forms.FileInput(attrs={'class':'form-file','accept':'images/*'}))
    cook_time=forms.CharField(max_length=3,required=False,widget=forms.TextInput(attrs={'class':'form-input','placeholder':'Tayyorlanish vaqti...'}))

    class Meta:
        model=UserRecipe
        fields=['categories','ingredients','title','description','image','cook_time']
        