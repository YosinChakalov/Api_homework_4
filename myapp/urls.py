from django.urls import path,include
from .views import *

urlpatterns = [
    path('',books),
    path('book_actions/<int:pk>',book_actions)
]
