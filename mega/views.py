from django.shortcuts import render


def catchments(request):
    """MEGA Park market study: catchments of the 11 largest Minsk shopping centres."""
    return render(request, "mega/catchments.html")


def huff(request):
    """MEGA Park market study: Huff gravity model, 3D."""
    return render(request, "mega/huff.html")


def transport(request):
    """MEGA Park market study: public transport, MEGA vs Green City."""
    return render(request, "mega/transport.html")
