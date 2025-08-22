# Pylingo

Pylingo es una herramienta de línea de comandos (CLI) que utiliza la IA de Gemini para analizar y traducir fragmentos de código.

## Características

- **Explicar código**: Obtén una explicación en español de un fragmento de código en cualquier lenguaje.
- **Traducir código**: Traduce un fragmento de código a Python.

## Requisitos

- Python 3.6+
- La CLI de Gemini debe estar instalada y configurada en tu sistema.

## Instalación

1. Clona este repositorio:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   ```
2. Navega al directorio del proyecto:
   ```bash
   cd pylingo
   ```

## Uso

Para utilizar Pylingo, ejecuta el script `pylingo.py` desde tu terminal con uno de los siguientes subcomandos:

### Explicar Código

Para obtener una explicación de un fragmento de código, utiliza el subcomando `explicar` seguido del código entre comillas.

```bash
python pylingo.py explicar "def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)"
```

### Traducir Código a Python

Para traducir un fragmento de código a Python, utiliza el subcomando `traducir` seguido del código entre comillas.

```bash
python pylingo.py traducir "function factorial(n) {
    if (n === 0) {
        return 1;
    }
    return n * factorial(n - 1);
}"
```
