import json
from pathlib import Path

CONF = {}

# SIEMPRE apunta al archivo real
BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"


def cargar_configuracion() -> None:
    global CONF

    try:
        print(f"📂 Cargando config desde: {CONFIG_FILE}")

        with open(CONFIG_FILE, "r", encoding="utf-8") as archivo:
            CONF = json.load(archivo)

        print(f"✔ Hosts cargados: {len(CONF.get('hosts', []))}")

    except Exception as e:
        print(f"❌ Error cargando config: {e}")
        CONF = {"hosts": [], "timeout": 2.0}


def obtener_hosts() -> list:
    return CONF.get("hosts", [])


def obtener_timeout() -> float:
    return CONF.get("timeout", 2.0)