from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def author_profile(request, author_name):
    """Muallif haqida ma'lumotni ko'rsatish."""
    return HttpResponse(f"<h1>Authors App: {author_name} profili</h1><p>Ushbu muallifning tarjimai holi va asarlari ro'yxati.</p>")

def all_authors(request):
    """Barcha mualliflarning qisqa ro'yxatini ko'rish."""
    return HttpResponse("<h1>Authors App: Mualliflar ro'yxati</h1><p>Barcha mualliflarning alifbo bo'yicha ro'yxati.</p>")