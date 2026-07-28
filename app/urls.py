from django.urls import path
from . import views

urlpatterns = [
    path('get/',views.get),
    path('get/<int:pk>/',views.get_pk),
    path('newprod',views.new_product),
    path('update/<int:pk>/',views.update_product),
    path('del/<int:pk>/',views.delete_product),
]
