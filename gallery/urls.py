from django.urls import path
from .views import *

urlpatterns = [

    path('', home, name='home'),

    path(
        'delete/<int:id>/',
        delete_artwork,
        name='delete_artwork'
    ),

    path(
        'update/<int:id>/',
        update_artwork,
        name='update_artwork'
    ),

]