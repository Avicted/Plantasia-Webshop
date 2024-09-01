from datetime import datetime
from django.shortcuts import render, reverse, get_object_or_404
from django.views import View
from django.http import HttpResponse, HttpResponseRedirect

from app1.models import Card
from app1.forms import CreateCardForm


class AddCardDjFormView(View):
    '''
    This view is similar to AddCardView except we use a Django form here instead of a HTML form
    '''
    def get(self, request):
        form = CreateCardForm()
        return render(request, "create_card_dj_form.html", {"form": form})

    def post(self, request):
        form = CreateCardForm(request.POST)

        if form.is_valid():
            cd = form.cleaned_data
            color = cd['color']
            price = cd['price']

            card = Card(color=color, height=price)
            card.save()
            return HttpResponseRedirect(reverse("list-all-cards-view"))
        return render(request, "create_card_dj_form.html", {"form": form})


class AddCardView(View):
    '''
    This view adds a new card based the color and price parameters provied via a HTML form
    '''
    def get(self, request):
        return render(request, "create_card_form.html")

    def post(self, request):
        color = request.POST.get("color", "")
        price = float(request.POST.get("price", 0.0))

        if len(color) > 0 and price > 0.0:
            card = Card(color=color, price=price)
            card.save()
            return HttpResponseRedirect(reverse("list-all-cards-view"))
        return HttpResponse("Cannot add the card because either the color is empty or the price is less 0.0")


class ListNCardView(View):
    '''
    This view returns a 'n' number of cards provided via a HTML form.
    '''
    def get(self, request):
        '''
        Returns HTML form
        '''
        return render(request, "input_card_count_form.html")

    def post(self, request):
        '''
        Return a specific number of cards based on the 'count' parameter provided via a HTML form.
        '''
        count = int(request.POST.get("count", 0))

        if count <= 0:
            return HttpResponse("Count can't be less than 0.")

        cards = Card.objects.all()[:count]
        return render(request, "list_cards.html", {"cards": cards, "current_datetime": datetime.now()})


def list_all_cards(request):
    '''
    Get a list of all the cards exist in the DB
    '''
    cards = Card.objects.all()
    return render(request, "list_cards.html", {"cards": cards, "current_datetime": datetime.now()})


def delete_card_view(request, pk):
    '''
    Delete an existing card from the DB based on the primary key i.e. id field
    '''
    item = get_object_or_404(Card, pk=pk)
    item.delete()
    return HttpResponse("Card is deleted successfully.")


def greet_view(request, name):
    return HttpResponse(f"Hello {name}!")


def addition_view(request, num1, num2):
    return HttpResponse(f"{num1} + {num2} = {num1 + num2}")


def get_cards(request, count):
    colors = ["red", "blue", "yellow"]
    colors = colors[:count]
    return render(request, "list_cards.html", {"colors": colors, "current_datetime": datetime.now()})
