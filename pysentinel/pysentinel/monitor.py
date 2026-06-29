import network
import config
import data
import logger
import time


def ejecutar_monitorizacion() -> None:
    """
    Ejecuta la monitorización de red para todos los hosts configurados.
    Verifica DNS y estado de puertos.
    """
    try:
        print("Iniciando tareas de comprobacion...")
        inicio = time.time()

        lista_hosts = config.obtener_hosts()
        timeout = config.obtener_timeout()

        for host in lista_hosts:
            dominio = host["domain"]

            print("=============================")
            print(f"Analizando objetivo: {dominio}")

            try:
                ip = network.resolver_dns(dominio)

                if not ip:
                    print(f"ERROR DNS: No se pudo resolver {dominio}")
                    logger.registrar(f"Fallo DNS para {dominio}", "ERROR")
                    data.estado_actual[dominio] = "CAIDO"
                    data.historico.append(
                        f"INCIDENCIA: Host {dominio} inaccesible (DNS)"
                    )
                    continue

                print(f"DNS OK: {ip}")
                logger.registrar(f"DNS OK para {dominio}")

                data.estado_actual[dominio] = {
                    "ip": ip,
                    "puertos": {}
                }

                for puerto in host["ports"]:
                    print(f"Verificando puerto {puerto}...")

                    estado, ms = network.chequear_puerto(
                        dominio, puerto, timeout
                    )

                    if estado:
                        print(f"[ABIERTO] {ms:.2f} ms")

                        data.estado_actual[dominio]["puertos"][str(puerto)] = "ABIERTO"
                        data.historico.append(
                            f"Puerto {puerto} abierto en {dominio}"
                        )
                    else:
                        print("[CERRADO] No responde")

                        data.estado_actual[dominio]["puertos"][str(puerto)] = "CERRADO"
                        logger.registrar(
                            f"Fallo TCP puerto {puerto} en {dominio}",
                            "ERROR"
                        )
                        data.historico.append(
                            f"INCIDENCIA: Puerto {puerto} cerrado en {dominio}"
                        )

            except Exception as e:
                logger.registrar(str(e), "ERROR")
                print(f"Error inesperado con {dominio}: {e}")

        fin = time.time()

        print("=============================")
        print(f"Monitorizacion finalizada en {fin - inicio:.2f} segundos.")

    except Exception as e:
        logger.registrar(str(e), "CRITICAL")
        print("Error general en la monitorización.")
        