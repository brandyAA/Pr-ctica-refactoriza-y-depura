import socket
import time
import ipaddress


def resolver_dns(host: str) -> str | None:
    """Resuelve un dominio a su dirección IP."""
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return None


def chequear_puerto(host: str, p: int, timeout: float = 2.0) -> tuple[bool, float]:
    """
    Verifica si un puerto está abierto y mide el tiempo de respuesta.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)

    try:
        inicio = time.time()
        s.connect((host, p))
        fin = time.time()

        tiempo_total = (fin - inicio) * 1000
        return True, tiempo_total

    except (socket.timeout, ConnectionRefusedError):
        return False, 0

    finally:
        s.close()


def es_ip_valida(ip_str: str) -> bool:
    """Valida si una cadena es una dirección IP válida."""
    try:
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        return False
    