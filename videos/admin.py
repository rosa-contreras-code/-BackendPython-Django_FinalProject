from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Video
from .models import Usuario
from .models import Video_Usuario

admin.site.register(Video)
admin.site.register(Usuario)
admin.site.register(Video_Usuario)