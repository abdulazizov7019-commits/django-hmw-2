from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def book_list(request):
    """Barcha kitoblar ro'yxatini ko'rsatish."""
    return HttpResponse("<h1>Books App: Kitoblar Katalogi</h1><p>Kutubxonadagi barcha kitoblar shu yerda.</p>")

def book_detail(request, book_id):
    """Alohida kitob haqida batafsil ma'lumot funksiyasi."""
    return HttpResponse(f"<h1>Books App: Kitob ID: {book_id}</h1><p>Tanlangan kitobning muallifi va nashr yili.</p>")