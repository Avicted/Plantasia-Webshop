"""myproj URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path, include
from django.views.generic import TemplateView
from app1.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('greet/<str:name>/', greet_view, name="greet-view"),
    path('plus/<int:num1>/<int:num2>/', addition_view, name="addition-view"),
    path('cards/<int:count>/', get_cards, name="get-cards"),

    path('allcards/', list_all_cards, name="list-all-cards-view"),
    path('ncards/', ListNCardView.as_view(), name="list-n-card-view"),
    path('addcard/', AddCardView.as_view(), name="add-card-view"),
    path('addcarddjform/', AddCardDjFormView.as_view(), name="add-card-dj-form-view"),
    path('deletecard/<int:pk>/', delete_card_view, name="delete-card-view"),

    # Include Card's REST API endpoints
    path('api/cards/', include('app1.api.urls')),

    # Include User's REST API endpoints
    path('api/accounts/', include('accounts_app.api.urls')),

    # Serve the react app
    path('shop/', TemplateView.as_view(template_name='index.html'))
]
