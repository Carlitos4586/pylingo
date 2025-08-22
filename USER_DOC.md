# Pylingo: Your Python Interface to Gemini API

Pylingo is a Python project designed to simplify interactions with the Google Gemini API. It provides a straightforward way to leverage Gemini's capabilities for various language-related tasks directly from your Python applications.

## Features

*   **Text Generation:** Easily generate text responses from prompts using the Gemini Pro model.
*   **API Key Management:** Integrates with environment variables for secure API key handling.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/pylingo.git
    cd pylingo
    ```
    (Assuming it's a git repository, if not, user will have the files already)

2.  **Install dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```
    *Note: If `requirements.txt` is empty, you might need to install `google-generativeai` manually:*
    ```bash
    pip install google-generativeai
    ```

## Configuration

To use Pylingo, you need a Google Gemini API key.

1.  **Obtain an API Key:**
    If you don't have one, you can obtain a Gemini API key from the Google AI Studio: https://aistudio.google.com/

2.  **Set up your API Key:**
    It is highly recommended to set your API key as an environment variable named `GEMINI_API_KEY`.
    *   **Linux/macOS:**
        ```bash
        export GEMINI_API_KEY="YOUR_API_KEY"
        ```
        (Add this to your `~/.bashrc`, `~/.zshrc`, or equivalent for permanent access)
    *   **Windows (Command Prompt):**
        ```cmd
        set GEMINI_API_KEY="YOUR_API_KEY"
        ```
    *   **Windows (PowerShell):**
        ```powershell
        $env:GEMINI_API_KEY="YOUR_API_KEY"
        ```
    Alternatively, you can pass the API key directly when initializing the Gemini API client (refer to the `pylingo.py` examples).

## Usage

### Basic Text Generation

You can use `pylingo.py` directly to generate text:

```bash
python pylingo.py
```

This will execute the `main` function in `pylingo.py`, which sends a predefined prompt to the Gemini API and prints the response.

### Integrating into Your Project

You can import and use the `GeminiAPI` class in your own Python scripts:

```python
from pylingo.gemini_api import GeminiAPI

# Initialize the API client (API key should be set as an environment variable)
api = GeminiAPI()

# Generate text
prompt = "What is the capital of France?"
response = api.generate_text(prompt)
print(f"Gemini says: {response}")

# Example with error handling
try:
    another_prompt = "Tell me a short story about a brave knight."
    story = api.generate_text(another_prompt)
    print(f"\nStory: {story}")
except Exception as e:
    print(f"An error occurred: {e}")
```

## Contributing

(Placeholder for future contributions)

## License

(Placeholder for license information)
