from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def checkout_book(request, book_id):
    """Kitobni o'quvchiga berish (ijaraga berish) jarayonini boshlash."""
    return HttpResponse(f"<h1>Borrow App: Kitob ID {book_id} ijaraga berildi.</h1>")

def return_book(request, book_id):
    """Kitobni qaytarib olish jarayoni."""
    return HttpResponse(f"<h1>Borrow App: Kitob ID {book_id} muvaffaqiyatli qaytarib olindi.</h1>")
