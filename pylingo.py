"""
Módulo principal para la aplicación de línea de comandos Pylingo.

Este script proporciona una interfaz de línea de comandos (CLI) para interactuar
con un modelo de lenguaje (Gemini) para explicar o traducir fragmentos de código.

Utiliza `argparse` para el manejo de argumentos y `logging` para la gestión de logs.
La interacción con el modelo Gemini se maneja a través del módulo `gemini_api`.
"""

import argparse
import logging

from gemini_api import llamar_a_gemini

# Configuración básica de logging
# Se configura el nivel de INFO para mostrar mensajes informativos y de error.
# El formato incluye el nivel del mensaje y el mensaje en sí.
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def _parse_arguments():
    """
    Configura y parsea los argumentos de la línea de comandos para Pylingo.

    Define los subcomandos 'explicar' y 'traducir', cada uno esperando
    un argumento posicional 'texto_codigo'.

    Returns:
        argparse.Namespace: Un objeto que contiene los argumentos parseados.
    """
    parser = argparse.ArgumentParser(
        description="Una herramienta CLI para analizar y traducir código con IA."
    )
    # Configura los subcomandos obligatorios 'accion'
    subparsers = parser.add_subparsers(
        dest="accion",  # Nombre del atributo donde se almacenará el subcomando
        required=True,  # Hace que el subcomando sea obligatorio
        help="Acción a realizar: 'explicar' o 'traducir'",
    )

    # Subcomando 'explicar': para obtener explicaciones de código
    parser_explicar = subparsers.add_parser(
        "explicar", help="Explica un fragmento de código."
    )
    parser_explicar.add_argument(
        "texto_codigo", type=str, help="El fragmento de código a explicar."
    )

    # Subcomando 'traducir': para traducir código (ej. a otro lenguaje de programación o natural)
    parser_traducir = subparsers.add_parser(
        "traducir", help="Traduce un fragmento de código a Python."
    )
    parser_traducir.add_argument(
        "texto_codigo", type=str, help="El fragmento de código a traducir."
    )

    return parser.parse_args()


def main():
    """
    Función principal que ejecuta la aplicación Pylingo CLI.

    Parsear los argumentos de la línea de comandos, llama a la función
    de integración con Gemini y maneja posibles errores durante la ejecución.
    """
    args = _parse_arguments()

    logging.info("Obteniendo respuesta de Gemini... 🧠")
    try:
        # Llama a la función que interactúa con el modelo Gemini
        respuesta = llamar_a_gemini(args.accion, args.texto_codigo)
        print("\n--- Respuesta de PyLingo ---")
        print(respuesta)
    except Exception as e:
        # Captura cualquier excepción general y registra el error
        logging.error(f"Ocurrió un error inesperado al procesar tu solicitud: {e}")
        print(f"\n--- Error en PyLingo ---")
        print(
            f"Ocurrió un error inesperado. Por favor, revisa los logs para más detalles."
        )


if __name__ == "__main__":
    # Punto de entrada principal del script
    main()
