# from django.contrib import admin
from django.urls import path
# from django.conf.urls.static import static
# from django.conf import settings
from . import views

urlpatterns = [
    # path('', admin.site.urls),
    path('', views.index, name="index"),
] 
