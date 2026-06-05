from django.contrib import admin
from . import models

# Register your models here.
@admin.register(models.CustomUser)
class UserAdmin(admin.ModelAdmin):
    list_display=('first_name','last_name','phone_number','email','slug')
    list_display_links=('phone_number',)
    list_editable=('email',)
    list_filter=('first_name','last_name')
    search_fields=('first_name','last_name','email')
    list_per_page=10

admin.site.register(models.Category)
admin.site.register(models.Ingredient)

@admin.register(models.UserRecipe)
class UserAdmin(admin.ModelAdmin):
    list_display=('title','description','cook_time','slug','created_at')
    list_display_links=('title',)
    list_editable=('description',)
    list_filter=('title','cook_time')
    search_fields=('title','cook_time')
    list_per_page=10