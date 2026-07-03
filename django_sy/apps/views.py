from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Salom Djangobek")

def room(request):
    return HttpResponse("Salom xona django")

def soon(request):
    return HttpResponse("Hovli")

def sponge(request):
    return HttpResponse("ko\'cha")

def dijongo(request):
    return HttpResponse("yo\'l")