from django.contrib import admin
from .models import User, BestDeal
# Register your models here.

class UserAdmin(admin.ModelAdmin):
    list_display = ('name','phone_no','email','password','address')
    search_fields = ('name','phone_no','email',)

admin.site.register(User,UserAdmin)
admin.site.register(BestDeal)