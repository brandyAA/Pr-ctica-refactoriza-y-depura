# Práctica 1.3.1 – Audita, Refactoriza y Depura

## 📖 Introducción

Para desarrollar esta práctica se descargó y ejecutó el proyecto **PySentinel**, con el objetivo de comprender su funcionamiento antes de realizar cualquier modificación.

Posteriormente, se analizó la estructura del proyecto, identificando la responsabilidad de cada uno de sus módulos:

- `main.py`
- `config.py`
- `monitor.py`
- `network.py`
- `reports.py`
- `logger.py`
- `data.py`


Además, se estudió el flujo de información entre ellos para facilitar el proceso de auditoría y refactorización.

---

## 🔍 Fase de Auditoría

Durante la revisión del código se detectaron diversas oportunidades de mejora relacionadas con la calidad y mantenibilidad del proyecto:

- Apertura y cierre manual de archivos.
- Escasa documentación de funciones.
- Ausencia de anotaciones de tipos (*Type Hints*).
- Uso de excepciones demasiado generales.
- Código repetitivo en diferentes partes del sistema.
- Variables y funciones con nombres poco descriptivos.

---

## 🛠️ Fase de Refactorización

Con el objetivo de mejorar la mantenibilidad del proyecto sin modificar su funcionamiento, se aplicaron las siguientes mejoras.

### `config.py`

- Eliminación de código innecesario.
- Incorporación de **docstrings** siguiendo **PEP 257**.
- Añadido de **Type Hints** (**PEP 484**).
- Uso de `with open()` para un manejo seguro de archivos.
- Sustitución de excepciones genéricas por excepciones específicas.

### `logger.py`

- Documentación de las funciones principales.
- Incorporación de **Type Hints**.
- Uso de `with open()` para el manejo de archivos.
- Mejora del manejo de errores.
- Uso de **f-strings** y logging estructurado.

### `main.py`

- Separación del menú principal en la función `mostrar_menu()`.
- Organización del código siguiendo las recomendaciones de **PEP 8**.
- Manejo de la excepción `KeyboardInterrupt`.
- Reestructuración del flujo principal del programa.

### `monitor.py`

- Mejora de los nombres de variables para aumentar la legibilidad.
- Manejo de errores por host sin detener la ejecución global.
- Registro de eventos importantes mediante logs.
- Incorporación de **Type Hints** y **docstrings**.

### `network.py`

- Manejo de excepciones específicas relacionadas con `socket`.
- Cierre seguro de conexiones utilizando `finally`.
- Validación de direcciones IP.
- Documentación de las funciones.

### `reports.py`

- Uso de `with open()` para la generación de reportes.
- Manejo de errores durante la escritura de archivos.
- Mejora de la estructura y legibilidad del código.

---

## ✅ Buenas prácticas aplicadas

Durante la refactorización se siguieron las siguientes recomendaciones y estándares de Python:

- **PEP 8** — Estilo y formato del código.
- **PEP 20** — Principios de diseño de Python (*The Zen of Python*).
- **PEP 257** — Documentación mediante *docstrings*.
- **PEP 484** — Anotaciones de tipos (*Type Hints*).

Asimismo, se consideró el uso de herramientas de análisis estático para mejorar la consistencia y calidad del código.

---

## ✔️ Validación

Una vez finalizada la refactorización, se ejecutó nuevamente la aplicación para comprobar que todas sus funcionalidades continuaran operando correctamente.

Se verificó el correcto funcionamiento de:

- Monitorización de hosts.
- Resolución DNS.
- Comprobación de puertos.
- Generación de reportes.
- Registro de eventos.

El comportamiento observado fue equivalente al de la versión original del proyecto.

<img width="1625" height="1183" alt="Captura de pantalla 2026-06-29 193401" src="https://github.com/user-attachments/assets/94e60c64-7ca8-435c-8198-59b79435c3b8" />

<img width="1176" height="1147" alt="Captura de pantalla 2026-06-29 193407" src="https://github.com/user-attachments/assets/f0e0c179-ff6b-4d63-b9b0-1eea9d68b42c" />



## 📌 Conclusión

Las modificaciones realizadas mejoran significativamente la:

- Legibilidad del código.
- Organización del proyecto.
- Mantenibilidad.
- Robustez frente a errores.

Todo ello sin alterar la funcionalidad original de la aplicación, cumpliendo así los objetivos establecidos para la práctica.
