from django.shortcuts import render
from django.views.generic import View,TemplateView
from django.http import HttpResponse
# Class Based Views

class HelloWorld(View):
    def get(self, request):
        return HttpResponse('<h1 style=" color:red">Hello, This is a http response  comes from class  based view</h1>')
        

class TemplateCBV(TemplateView):
    template_name = 'testapp/results.html'


#Send context Dictionary using CBVs
class TemplateCBV2(TemplateCBV):
    template_name = 'testapp/result2.html'
    def get_context_data(self,**kwargs):
        print('My method')
        context=super().get_context_data(**kwargs)

        context['name'] = 'Nobita'
        context['rollno'] = '101'
        context['course'] = 'Django'

        return context
