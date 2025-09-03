from django.contrib import admin

# Из модуля models импортируем
from .models import Category
from .models import Location
from .models import Post

# регистрируем
admin.site.register(Category)
admin.site.register(Location)
admin.site.register(Post)
