import json
import os
import datetime
import data


def crear_carpetas() -> None:
    """Crea la carpeta reports si no existe."""
    if not os.path.exists("reports"):
        os.mkdir("reports")


def generar_json() -> None:
    """Genera el reporte JSON de la infraestructura."""
    crear_carpetas()

    try:
        with open("reports/resumen.json", "w", encoding="utf-8") as f:
            json.dump(data.estado_actual, f, indent=4)

        print("Reporte JSON generado en reports/resumen.json")

    except (OSError, TypeError) as e:
        print(f"Error al generar JSON: {e}")


def generar_txt() -> None:
    """Genera el reporte TXT de la infraestructura."""
    crear_carpetas()

    try:
        with open("reports/resumen.txt", "w", encoding="utf-8") as f:
            f.write("=== REPORTE DE INFRAESTRUCTURA PYSENTINEL ===\n")
            f.write(f"Fecha: {datetime.datetime.now()}\n\n")

            for host, info in data.estado_actual.items():
                f.write(f"HOST: {host}\n")

                if info == "CAIDO":
                    f.write("ESTADO GENERAL: CAIDO / OFFLINE\n")
                else:
                    f.write(f"IP: {info['ip']}\n")

                    for puerto, estado in info["puertos"].items():
                        f.write(f"  - Puerto {puerto}: {estado}\n")

                f.write("\n")

        print("Reporte TXT generado en reports/resumen.txt")

    except OSError as e:
        print(f"Error al generar TXT: {e}")
        