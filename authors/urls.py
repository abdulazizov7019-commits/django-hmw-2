
from django.urls import path
from . import views

urlpatterns = [
    # author_profile funksiyasi uchun URL: /authors/profile/ali/
    path('profile/<str:author_name>/', views.author_profile, name='author_profile'),

    # all_authors funksiyasi uchun URL: /authors/all/
    path('all/', views.all_authors, name='all_authors'),
]