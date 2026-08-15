from django.http import HttpResponse
class AppMaintainanceMiddleware(object):
    def __init__(self,get_response):
        self.get_response = get_response 

    def __call__(self,request):
        print('Middleware under maintainance')
        return HttpResponse('<h1>Currently Application is under maintainance...Please try after some time</h1>')
    