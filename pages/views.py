import json

from django.conf import settings
from django.shortcuts import render


def index(request):
    with open(settings.BASE_DIR / 'matches_data.json', encoding='utf-8') as f:
        matches = json.load(f)
    return render(request, 'pages/index.html', {'matches': matches})


def about(request):
    return render(request, 'pages/iletisim.html')
