from django.shortcuts import render
from django.utils.timezone import now

# Create your views here.
# core/views.py

def home(request):
    return render(request, "core/home.html",  {"now": now()})

def links(request):
    return render(request, 'core/links.html')

def add_links(request):
    return render(request, 'core/add_links.html')

def text_train_chatbot(request):
    return render(request, 'core/text_train_chatbot.html')

def quality(request):
    return render(request, 'core/quality.html')

def model(request):
    return render(request, 'core/model.html')

def test_bot(request):
    return render(request, 'core/test_bot.html')

def appearance(request):
    return render(request, 'core/appearance.html')

def settings(request):
    return render(request, 'core/settings.html')