from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request,'blog/index.html')
def toyota(request):
    return render(request,'blog/toyota.html')
def honda(request):
    return render(request,'blog/honda.html')
def renault(request):
    return render(request,'blog/renault.html')
def football(request):
    return render(request,'blog/football.html')
def hockey(request):
    return render(request,'blog/hockey.html')
def basketball(request):
    return render(request,'blog/basketball.html')