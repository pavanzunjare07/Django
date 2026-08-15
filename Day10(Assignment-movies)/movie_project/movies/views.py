from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.
#Dummy movie data
movies = [
    {'id': 1, 'title': 'Inception', 'year': 2010, 'poster': 'inception.jpg'},
    {'id': 2, 'title': 'Interstellar', 'year': 2014, 'poster': 'interstellar.jpeg'},
    {'id': 3, 'title': 'The Dark Knight', 'year': 2008, 'poster': 'the_dark_knight.jpg'},
    {'id': 4, 'title': 'Avatar', 'year': 2009, 'poster': 'avatar.jpg'},
    {'id': 5, 'title': 'Titanic', 'year': 1997, 'poster': 'titanic.png'},
]
def home_view(request):
    return render(request,'movies/home.html')

def movie_list_view(request):
    return render(request, 'movies/movie_list.html',{'movies':movies})

def movie_detail_view(request,id):
    movie = None
    for m in movies:
        if m['id'] == id:
            movie = m
            break
    return render(request,'movies/movie_details.html',{'movie':movie})
            
def movie_json_view(rquest):
    return JsonResponse({'movies':movies})
