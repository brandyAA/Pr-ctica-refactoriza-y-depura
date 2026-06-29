import sys

import config
import data
import logger
import monitor
import reports



def mostrar_menu() -> None:
    """Muestra el menú principal de la aplicación."""
    print("\n" + "*" * 30)
    print("      PySentinel CLI v1.0")
    print("*" * 30)
    print("1. Mostrar hosts configurados")
    print("2. Ejecutar monitorizacion de red")
    print("3. Ver estado actual de infraestructura")
    print("4. Generar reportes (JSON y TXT)")
    print("5. Consultar historial de eventos")
    print("6. Salir")


def main() -> None:
    """Ejecuta el menú principal de PySentinel."""

    config.cargar_configuracion()

    print("DEBUG HOSTS:", config.obtener_hosts())

    # Prueba para verificar que se cargó el config.json
    print("CONF =", config.CONF)
    print("HOSTS =", config.obtener_hosts())

    logger.registrar("Aplicacion PySentinel iniciada")

    while True:
        mostrar_menu()

        try:
            opcion = input("\nSeleccione una accion: ")

            if opcion == "1":
                print("\n--- Hosts Configurados ---")
                for host in config.obtener_hosts():
                    print(
                        f"Dominio: {host['domain']} | "
                        f"Puertos a vigilar: {host['ports']}"
                    )

            elif opcion == "2":
                monitor.ejecutar_monitorizacion()

            elif opcion == "3":
                print("\n--- Estado General ---")

                if not data.estado_actual:
                    print("No hay datos. Ejecute la monitorizacion primero.")
                else:
                    for destino, estado in data.estado_actual.items():
                        print(f"Destino: {destino} -> {estado}")

            elif opcion == "4":
                if not data.estado_actual:
                    print(
                        "\nDebe ejecutar la monitorizacion "
                        "antes de generar reportes."
                    )
                else:
                    reports.generar_json()
                    reports.generar_txt()

            elif opcion == "5":
                print("\n--- Historial de Eventos ---")

                if not data.historico:
                    print("No hay eventos registrados en esta sesion.")
                else:
                    for evento in data.historico:
                        print(f"- {evento}")

            elif opcion == "6":
                print("\nCerrando PySentinel... ¡Hasta luego!")
                logger.registrar("Aplicacion cerrada por el usuario")
                sys.exit(0)

            else:
                print("\nOpcion invalida. Intente de nuevo.")

        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario.")
            logger.registrar("Interrupcion por teclado", "WARNING")
            sys.exit(0)


if __name__ == "__main__":
    main()