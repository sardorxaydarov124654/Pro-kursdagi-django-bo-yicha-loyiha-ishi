from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager
from django.utils.text import slugify
import uuid

# Create your models here.
class CustomUserManeger(BaseUserManager):
    def create_user(self,email,password=None,**extra_fields):
        if not email:
            raise ValueError("Email bo'ishi shart")
        
        email=self.normalize_email(email)
        user=self.model(email=email,**extra_fields)
        user.set_password(password)
        user.save()

    def create_superuser(self,email,password=None,**extra_fields):
        extra_fields.setdefault("is_staff",True)
        extra_fields.setdefault("is_superuser",True)

        return self.create_user(email,password,**extra_fields)
    
class CustomUser(AbstractUser):
    username=None

    email=models.EmailField(unique=True,blank=False)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['first_name','last_name']

    phone_number=models.CharField(max_length=20,blank=False,unique=True)
    avatar=models.ImageField(upload_to="images/",default="images/default.jpg",blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    slug=models.SlugField(unique=True,blank=True)

    objects=CustomUserManeger()

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(f'{self.first_name}-{self.last_name}-{str(uuid.uuid4())[:3]}')
        super().save(*args,**kwargs)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Category(models.Model):
    name=models.CharField(max_length=50,unique=True)
    slug=models.SlugField(unique=True,blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.name)
        super().save(*args,**kwargs)

    def __str__(self):
        return self.name
    
class Ingredient(models.Model):
    name=models.CharField(max_length=50,unique=True)
    slug=models.SlugField(unique=True,blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.name)
        super().save(*args,**kwargs)

    def __str__(self):
        return self.name

class UserRecipe(models.Model):
    author=models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='recipes',
    )

    categories=models.ManyToManyField(
        Category,
        related_name='recipes',
    )

    ingredients=models.ManyToManyField(
        Ingredient,
        related_name='recipes'
    )

    title=models.CharField(max_length=200,blank=False)
    description=models.TextField()
    image=models.ImageField(upload_to='images/',blank=True,null=True)
    cook_time=models.PositiveIntegerField(blank=False)
    slug=models.SlugField(blank=True,unique=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(f"{self.title}-{str(uuid.uuid4())[:4]}")
        super().save(*args,**kwargs)

    def __str__(self):
        return f'{self.title}-{self.author.email}'