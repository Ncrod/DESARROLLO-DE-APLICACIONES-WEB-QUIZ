import os

import dns.resolver
from mongoengine import connect

_connected = False


def _usar_dns_publico():
    """Red local rechaza consultas SRV; se fuerza resolver publico solo para este proceso."""
    resolver = dns.resolver.Resolver(configure=False)
    resolver.nameservers = ["8.8.8.8", "1.1.1.1"]
    dns.resolver.default_resolver = resolver


def connect_mongo():
    """Punto unico de conexion a MongoDB. Cambiar de motor/host = tocar solo este archivo."""
    global _connected
    if _connected:
        return

    _usar_dns_publico()
    connect(
        db=os.environ.get("MONGO_DB_NAME", "BD_Tienda_Muebles"),
        host=os.environ.get("MONGO_URI"),
    )
    _connected = True
