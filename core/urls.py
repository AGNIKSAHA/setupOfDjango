from django.urls import path
from .views import home, say_hello

urlpatterns = [
    path("", home),
    path("say/",say_hello)
]
