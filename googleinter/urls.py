from django.urls import path,include
from . import views
from django.contrib import admin

urlpatterns = [
    path('admin/' ,admin.site.urls),
    path('signin', views.signin, name="signin"),
    path('', views.home, name="home"),
    path("logout_view", views.logout_view, name="logout_view"),
]