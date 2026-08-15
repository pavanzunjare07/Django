from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
# Create your views here.
#1st view -->profile_view
def profile_view(request):
    customerProfile = {
        'name':'Doremon',
        'email':'dora@gmail.com',
        'memership':'Premium',
    }
    return JsonResponse(customerProfile)

#2nd view --> dashboard_view
def dashboard_view(request):
    customer_dashboard = """
        <h1 style ='color:violet; font-size:60px'>
            Welcome to customer Dashboard...
        </h1>
        """
    return HttpResponse(customer_dashboard)