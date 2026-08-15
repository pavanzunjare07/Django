from django.shortcuts import render
from django.http import HttpResponse, JsonResponse


#plain text response
def text_view(request):
    return HttpResponse('This is a plain text')

#HTML response
def html_view(request):
     html = """
        <html>
        <head>
            <title> My Page </title>
        </head>
        <body>
            <h1>This is HTML Response Cenerated by html_view </h1>
            <p>This is random para</p>
            <h2 style='color:red'>HTML text with css</h1>
        </body>
        </html>"""
     return HttpResponse(html)

#json response
def json_view(request):
     data = {
          #key : value
          'name':'pavan1',
          'language':'python',
          'framework':'django',
     }
     return JsonResponse(data)