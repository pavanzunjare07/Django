from django.shortcuts import render
from django.http import JsonResponse, HttpResponse

# 1st view --->product_list
def product_list(request):
    data = ['Laptop','Mouse','Keyboard','CPU']
    dict ={"data":data}
    return JsonResponse(dict)

#2nd view --->product_details
def product_details(request, product_id):
    details = f""" <h1 style = 'color:crimson'>Product detail for product ID:{product_id}</h1>"""
    return HttpResponse(details)