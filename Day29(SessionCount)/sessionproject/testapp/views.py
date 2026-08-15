
from django.shortcuts import render

# Create your views here.

def page_count_view(request):
    print(request.COOKIES)
    count = request.session.get('count',0)
    count += 1
    request.session['count'] = count
    #set expiry for the session
    request.session.set_expiry(0) # 0 means after closing the browser automatically session will be expired 
    return render(request, 'testapp/pageCount.html',{'count':count})

