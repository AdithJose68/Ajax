from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='base'),
    path('additem/', views.additem, name='additem'),
    path('getitem/', views.getitems, name='getitem'),
    path('edititem/', views.edititem, name='edititem'),
    path('updateitem/', views.updateitem, name='updateitem'),
    path('deleteitem/', views.deleteitem, name='deleteitem'),
]