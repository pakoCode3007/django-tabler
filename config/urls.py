"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import home, links, add_links, text_train_chatbot, quality, model, test_bot, appearance, settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('links/', links, name='links'),
    path('add_links/', add_links, name='add_links'),
    path('text_train_chatbot/', text_train_chatbot, name='text_train_chatbot'),
    path('quality/', quality, name='quality'),
    path('model/', model, name='model'),
    path('test_bot/', test_bot, name='test_bot'),
    path('appearance/', appearance, name='appearance'),
    path('settings/', settings, name='settings'),
]
