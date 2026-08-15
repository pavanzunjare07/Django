from django.shortcuts import render
import requests

# Create your views here.
def home_view(request):
    category = [
        'technology',
        'sports',
        'health',
        'business',
        'entertainment',
        'general',
    ]
    dict = {'category':category}
    return render(request,'testapp/home.html',context=dict)

def news_view(request,category):
    # API_KEY = '1651e4ea54564df5a6e4533d94798f9a'
    url = f'https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey=1651e4ea54564df5a6e4533d94798f9a'

    response = requests.get(url)
    data=response.json()

    #extract articles list from api response
    articles = data.get('articles',[]) if data.get('status') == 'ok' else []
    dict = {
        'articles':articles,
        'category':category,
    }
    return render(request, 'testapp/news_list.html',dict)