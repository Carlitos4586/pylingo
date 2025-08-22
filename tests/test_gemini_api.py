
import unittest
from unittest.mock import patch, MagicMock
import subprocess
import sys
import os

# Agrega el directorio padre al sys.path para encontrar el módulo gemini_api
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from gemini_api import llamar_a_gemini

class TestLlamarAGemini(unittest.TestCase):

    @patch('gemini_api.subprocess.run')
    def test_explicar_accion(self, mock_subprocess_run):
        """Prueba que la acción 'explicar' genere el prompt correcto."""
        mock_subprocess_run.return_value = MagicMock(stdout="Explicación de código", stderr="", returncode=0)
        
        texto_codigo = "print('Hola, mundo')"
        llamar_a_gemini("explicar", texto_codigo)
        
        prompt_esperado = f"Explica el siguiente fragmento de código en español: {texto_codigo}"
        comando_esperado = ["gemini", "--prompt", prompt_esperado]
        
        mock_subprocess_run.assert_called_once_with(comando_esperado, capture_output=True, text=True, check=True)

    @patch('gemini_api.subprocess.run')
    def test_traducir_accion(self, mock_subprocess_run):
        """Prueba que la acción 'traducir' genere el prompt correcto."""
        mock_subprocess_run.return_value = MagicMock(stdout="Traducción de código", stderr="", returncode=0)
        
        texto_codigo = "console.log('Hola, mundo')"
        llamar_a_gemini("traducir", texto_codigo)
        
        prompt_esperado = f"Traduce el siguiente fragmento de código a Python: {texto_codigo}"
        comando_esperado = ["gemini", "--prompt", prompt_esperado]
        
        mock_subprocess_run.assert_called_once_with(comando_esperado, capture_output=True, text=True, check=True)

    def test_accion_invalida(self):
        """Prueba que una acción inválida devuelva el mensaje de error correcto."""
        respuesta = llamar_a_gemini("invalid_action", "some_code")
        self.assertEqual(respuesta, "Acción no válida. Por favor usa 'explicar' o 'traducir'.")

    @patch('gemini_api.subprocess.run')
    def test_retorno_stdout_en_exito(self, mock_subprocess_run):
        """Prueba que la función devuelva el stdout del proceso si la ejecución es exitosa."""
        salida_esperada = "Esta es la salida estándar."
        mock_subprocess_run.return_value = MagicMock(stdout=salida_esperada, stderr="", returncode=0)
        
        respuesta = llamar_a_gemini("explicar", "codigo")
        self.assertEqual(respuesta.strip(), salida_esperada)

    @patch('gemini_api.subprocess.run')
    def test_manejo_calledprocesserror(self, mock_subprocess_run):
        """Prueba el manejo de la excepción CalledProcessError."""
        error_stderr = "Este es un error de subproceso."
        mock_subprocess_run.side_effect = subprocess.CalledProcessError(1, "cmd", stderr=error_stderr)
        
        respuesta = llamar_a_gemini("explicar", "codigo")
        self.assertIn("Error al ejecutar Gemini CLI", respuesta)
        self.assertIn(error_stderr, respuesta)

    @patch('gemini_api.subprocess.run')
    def test_manejo_filenotfounderror(self, mock_subprocess_run):
        """Prueba el manejo de la excepción FileNotFoundError."""
        mock_subprocess_run.side_effect = FileNotFoundError
        
        respuesta = llamar_a_gemini("explicar", "codigo")
        self.assertIn("El comando 'gemini' no se encontró", respuesta)

if __name__ == '__main__':
    unittest.main()
