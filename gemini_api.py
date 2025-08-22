"""
Módulo para la integración con la API/CLI de Gemini.

Este módulo contiene funciones para interactuar con el modelo de lenguaje Gemini
a través de su interfaz de línea de comandos, construyendo prompts y manejando
la ejecución de comandos externos.
"""

import subprocess

def llamar_a_gemini(accion: str, texto_codigo: str) -> str:
    """
    Construye un prompt específico y ejecuta el comando 'gemini' a través de subprocess.

    Esta función interactúa con la CLI de Gemini para obtener explicaciones o
    traducciones de fragmentos de código.

    Args:
        accion (str): La acción a realizar ('explicar' o 'traducir').
        texto_codigo (str): El fragmento de código que se va a procesar.

    Returns:
        str: La salida estándar del comando 'gemini' si la ejecución es exitosa,
             o un mensaje de error si ocurre una excepción.
    """
    # Construye el prompt basado en la acción solicitada
    if accion == "explicar":
        prompt = f"Explica el siguiente fragmento de código en español: {texto_codigo}"
    elif accion == "traducir":
        prompt = f"Traduce el siguiente fragmento de código a Python: {texto_codigo}"
    else:
        # Manejo de acción no válida, aunque argparse ya debería validarlo
        return "Acción no válida. Por favor usa 'explicar' o 'traducir'."

    try:
        # Define el comando a ejecutar. Se asume que 'gemini' está en el PATH
        # y que acepta el prompt como un argumento con '--prompt'.
        comando = ["gemini", "--prompt", prompt]
        
        # Ejecuta el comando externo
        # capture_output=True: Captura stdout y stderr.
        # text=True: Decodifica stdout y stderr como texto.
        # check=True: Lanza CalledProcessError si el comando devuelve un código de salida no cero.
        resultado = subprocess.run(comando, capture_output=True, text=True, check=True)
        
        return resultado.stdout.strip() # Devuelve la salida estándar, eliminando espacios en blanco extra
    except subprocess.CalledProcessError as e:
        # Captura errores específicos de la ejecución del subproceso
        return f"Error al ejecutar Gemini CLI: {e}\n{e.stderr.strip()}"
    except FileNotFoundError:
        # Captura el error si el comando 'gemini' no se encuentra
        return (
            "Error: El comando 'gemini' no se encontró. Asegúrate de que esté instalado y en tu PATH."
        )