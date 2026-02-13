import re
import json
import requests
from django.shortcuts import render
from django.http import JsonResponse, HttpResponse, HttpResponseBadRequest
from dmg_django.settings import GOOGLE_API_KEY
from django.views.decorators.http import require_GET
from dmg_django_app.modules.transformation.transform_or_load import query_items, receipt
from dmg_django_app.modules.common import Supermarkets

context = {"supermarket_names": [
    Supermarkets.CHECKERS, Supermarkets.MAKRO,
    Supermarkets.PNP, Supermarkets.SHOPRITE,
    Supermarkets.WOOLIES
]}

def product_autosuggestion(request):    
    return JsonResponse(query_items(request.GET.get('type-to-add'), request.GET.get('supermarket-choice')), safe=True)

def homepage(request):
    """The home page for the dmg_django_app."""
    return render(request, 'dmg_django_app/home.html')

def receiptify(request):
    """Display an interface for the user to choose products."""
    return render(request, 'dmg_django_app/receiptify.html', context)

def discounted_products(request):
    """Generate the product content of the searched product across all supermarkets."""
    context = {'supermarkets': query_items(request.GET.get('search-box'))}
    return render(request, 'dmg_django_app/discounted_products.html', context)

@require_GET
def maps_proxy(request):
    """
    Docstring for maps_proxy
    
    :param request: Description
    :return: Description
    :rtype: HttpResponse

    A proxy endpoint that sends a request to the Google Maps Embed API server
    and returns the response to the client.
    """

    query = request.GET.get('q', '').strip()

    # Basic input validation: reject empty or suspiciously long queries.
    if not query:
        return HttpResponseBadRequest("Missing 'q' parameter.")
    if len(query) > 500:
        return HttpResponseBadRequest("Query parameter too long.")
    # Only allow alphanumeric characters, spaces, +, commas, and hyphens.
    if not re.match(r'^[\w\s,+\-]+$', query):
        return HttpResponseBadRequest("Invalid characters in query.")
    
    google_url = "https://www.google.com/maps/embed/v1/search"
    try:
        response = requests.get(
            google_url,
            params={"key": GOOGLE_API_KEY, "q": query},
            timeout=5
        )
        response.raise_for_status()
    except requests.RequestException as e:
        return HttpResponse(f"Error contacting Google Maps API: {e}", status=502)
    
    return HttpResponse(response.content,
                        content_type=response.headers.get("Content-Type", "text/html")
    )

def near_me(request):
    """Displays supermarkets near the user."""
    supermarket_names = context.get('supermarket_names', [])
    query_substring = "+".join(supermarket_names)
    
    return render(request, 'dmg_django_app/near_me.html', {"source": f"/maps_proxy/?q={query_substring}"})

def get_receipt(request):
    """Generates slips of the listed products."""
    return JsonResponse(receipt(json.loads(request.body)), safe=True)

def supermarkets(request):
    """Generates supermarkets' chart template."""
    return render(request, 'dmg_django_app/supermarkets.html')