import datetime
import logging
import os
from pathlib import Path

if not os.path.exists("logs"):
    os.mkdir("logs")

logging.basicConfig(
    filename="logs/system.log",
    level=logging.DEBUG
)


def registrar(mensaje: str, tipo: str = "INFO") -> None:
    """
    Registra un evento en los archivos de log de la aplicación.

    Args:
        mensaje: Texto que se desea registrar.
        tipo: Nivel del evento (INFO, WARNING o ERROR).
    """
    ruta = Path("logs/app.log")

    try:
        ahora = datetime.datetime.now()

        with open(ruta, "a", encoding="utf-8") as archivo:
            linea = f"{ahora} [{tipo}] {mensaje}\n"
            archivo.write(linea)

        if tipo == "ERROR":
            logging.error(mensaje)
        elif tipo == "WARNING":
            logging.warning(mensaje)
        else:
            logging.info(mensaje)

    except OSError as error:
        print(f"No fue posible escribir el archivo de log: {error}")
             