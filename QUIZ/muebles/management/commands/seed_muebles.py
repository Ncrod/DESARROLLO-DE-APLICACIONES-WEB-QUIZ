from django.core.management.base import BaseCommand

from muebles.models import Mueble

PRODUCTOS = [
    dict(nombre="Sofá Nórdico 3 plazas", categoria="Salas", precio=899.99, stock=12,
         descripcion="Sofá de líneas rectas, tapizado en tela gris, patas de madera.",
         imagen_url="https://images.unsplash.com/photo-1555041469-a586c61ea9bc"),
    dict(nombre="Mesa de Centro Roble", categoria="Salas", precio=249.50, stock=20,
         descripcion="Mesa de centro en madera de roble macizo, acabado natural.",
         imagen_url="https://images.unsplash.com/photo-1533090161767-e6ffed986c88"),
    dict(nombre="Cama Queen Minimal", categoria="Dormitorio", precio=1199.00, stock=8,
         descripcion="Cama queen con cabecero tapizado en lino, estructura de pino.",
         imagen_url="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85"),
    dict(nombre="Silla Escandinava", categoria="Comedor", precio=129.00, stock=40,
         descripcion="Silla de comedor con asiento en madera curvada y patas metálicas.",
         imagen_url="https://images.unsplash.com/photo-1503602642458-232111445657"),
    dict(nombre="Mesa de Comedor Extensible", categoria="Comedor", precio=749.00, stock=6,
         descripcion="Mesa extensible para 6 a 8 personas, madera de haya.",
         imagen_url="https://images.unsplash.com/photo-1617806118233-18e1de247200"),
    dict(nombre="Escritorio Home Office", categoria="Oficina", precio=319.90, stock=15,
         descripcion="Escritorio compacto con cajón, ideal para espacios pequeños.",
         imagen_url="https://images.unsplash.com/photo-1518455027359-f3f8164ba6bd"),
    dict(nombre="Silla Ergonómica Oficina", categoria="Oficina", precio=210.00, stock=25,
         descripcion="Silla con soporte lumbar ajustable y reposabrazos regulables.",
         imagen_url="https://images.unsplash.com/photo-1580480055273-228ff5388ef8"),
    dict(nombre="Estante Modular", categoria="Almacenamiento", precio=180.00, stock=18,
         descripcion="Estante modular de madera y metal, 5 niveles.",
         imagen_url="https://images.unsplash.com/photo-1594620302200-9a762244a156"),
]


class Command(BaseCommand):
    help = "Carga productos de ejemplo en la coleccion 'productos' de MongoDB."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Borra los productos existentes antes de insertar.",
        )

    def handle(self, *args, **options):
        if options["reset"]:
            Mueble.objects().delete()
            self.stdout.write(self.style.WARNING("Colección 'productos' vaciada."))

        creados = 0
        for datos in PRODUCTOS:
            if not Mueble.objects(nombre=datos["nombre"]).first():
                Mueble(**datos).save()
                creados += 1

        self.stdout.write(self.style.SUCCESS(f"{creados} productos insertados."))
