from django.urls import path
from .views import *

urlpatterns = [
    path("signup/", Signup_View, name="signup"),
    path("", Login_View, name="login"),
    path("home/", Home_View, name="home"),
    path("details/<int:pk>/", Detail_View, name="details"),
    path("delete/<int:pk>/", Delete_view, name="delete"),
]