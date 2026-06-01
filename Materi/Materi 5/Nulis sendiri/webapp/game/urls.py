from django.urls import path
from . import views

urlpatterns = [
    # /game/ => halaman index
    path('', views.index),
    # /game/moba => Halaman moba
    path('moba/', views.moba),
    # /game/genshin => Halaman genshin
    path('genshin/', views.genshin),
    # /game/dota => Halaman dota
    path('dota/', views.dota),
]