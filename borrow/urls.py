
from django.urls import path
from . import views

urlpatterns = [
    # checkout_book funksiyasi uchun URL: /borrow/checkout/50/
    path('checkout/<int:book_id>/', views.checkout_book, name='checkout_book'),

    # return_book funksiyasi uchun URL: /borrow/return/50/
    path('return/<int:book_id>/', views.return_book, name='return_book'),
]