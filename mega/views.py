from django.conf import settings
from django.shortcuts import render


def _ctx():
    return {"mapbox_token": getattr(settings, "MAPBOX_TOKEN", "")}


def catchments(request):
    """MEGA Park market study: catchments of the 11 largest Minsk shopping centres."""
    return render(request, "mega/catchments.html", _ctx())


def huff(request):
    """MEGA Park market study: Huff gravity model, 3D."""
    return render(request, "mega/huff.html", _ctx())


def transport(request):
    """MEGA Park market study: public transport, MEGA vs Green City."""
    return render(request, "mega/transport.html", _ctx())
