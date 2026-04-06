from django.contrib import admin
from .models import Customer, Sales

# Register your models here.
#モデルを管理画面に表示出来るようにしている。

admin.site.register(Customer)
admin.site.register(Sales)
