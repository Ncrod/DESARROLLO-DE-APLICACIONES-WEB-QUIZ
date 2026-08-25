from mongoengine import Document, FloatField, IntField, StringField, URLField


class Mueble(Document):
    nombre = StringField(required=True, max_length=150)
    categoria = StringField(max_length=80)
    descripcion = StringField()
    precio = FloatField(required=True)
    stock = IntField(default=0)
    imagen_url = URLField()

    meta = {
        "collection": "productos",
        "ordering": ["categoria", "nombre"],
    }
