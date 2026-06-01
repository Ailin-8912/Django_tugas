from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Hello World!</h1>")

def detail(request):
    return HttpResponse("<h1>Ini Halaman Detail!</h1>")