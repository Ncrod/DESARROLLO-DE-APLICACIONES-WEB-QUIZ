from django.shortcuts import render

from .models import Mueble


def catalogo(request):
    productos = list(Mueble.objects())

    # Imágenes destacadas para el hero y la sección "nosotros":
    # se prefieren ambientes de sala/comedor por ser fotos de espacio completo.
    ambientes = [
        p
        for p in productos
        if p.imagen_url and p.categoria in ("Salas", "Comedor", "Dormitorio")
    ]
    hero = ambientes[0] if ambientes else None
    # El "about" toma otra categoría para no repetir la foto del hero.
    about = next(
        (p for p in ambientes if hero and p.categoria != hero.categoria),
        hero,
    )
    hero_img = hero.imagen_url if hero else None
    about_img = about.imagen_url if about else None

    return render(
        request,
        "muebles/catalogo.html",
        {"productos": productos, "hero_img": hero_img, "about_img": about_img},
    )
