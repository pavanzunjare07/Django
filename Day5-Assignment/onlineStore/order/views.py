from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

#1st view --->place_order
def place_order(request):
    return HttpResponse('<h1>Order Placed Successfully!</h1>')
 
 #2nd view --->order_history
def order_history(request):
    orders = [
        {'id':1,'item':'Laptop','status':'Delivered'},
        {'id':2,'item':'Mouse','status':'Pending'},
    ]
    dict = {'orders':orders}
    return JsonResponse(dict)




#create views for product app


