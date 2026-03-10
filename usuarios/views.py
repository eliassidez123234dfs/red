from django.shortcuts import render

def productos_view(request):
    productos = [
        {"nombre": "Silla Moderna", "precio": 120000},
        {"nombre": "Mesa Roble", "precio": 350000},
        {"nombre": "Lámpara Industrial", "precio": 80000},
    ]
    return render(request, "productos.html", {"productos": productos})  