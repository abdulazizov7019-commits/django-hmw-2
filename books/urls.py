
from django.urls import path
from . import views

urlpatterns = [
    # book_list funksiyasi uchun URL: /books/list/
    path('list/', views.book_list, name='book_list'),

    # book_detail funksiyasi uchun URL: /books/42/
    path('<int:book_id>/', views.book_detail, name='book_detail'),
]