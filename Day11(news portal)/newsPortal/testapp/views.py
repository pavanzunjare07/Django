from django.shortcuts import render

# Create your views here.

def news_info(request):
   return  render(request, 'testapp/index.html')

def movie_view(request):
    heading = "Movies Information Heading..." 
    type = 'movies'

    dict = {'heading':heading,'type':type}
    return render(request, 'testapp/news.html', context=dict)


def sport_view(request):
    heading = "Sports Information Heading..." 
    sub1 = "xyz in a nice movie"
    sub2 = "lucy is a nice movie"
    sub3 = "upcoming movie....."
    type = 'sports'

    dict = {'heading':heading,'type':type}
    return render(request, 'testapp/news.html', context=dict)

def politics_view(request):
    heading = "Politics Information Heading..." 
    sub1 = "xyz in a nice movie"
    sub2 = "lucy is a nice movie"
    sub3 = "upcoming movie....."
    type = 'politics'

    dict = {'heading':heading,'type':type}
    return render(request, 'testapp/news.html', context=dict)