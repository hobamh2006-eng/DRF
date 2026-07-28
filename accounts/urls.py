from django.urls import path
from . import views


urlpatterns = [
    path('enter/' , views.register),
    path('info/' , views.current_user),
    path('update/' , views.update_user),
]
