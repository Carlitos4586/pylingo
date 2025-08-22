# Pylingo: Technical Documentation

This document provides a technical overview of the Pylingo project, detailing its architecture, module functionalities, and development guidelines.

## Project Structure

```
pylingo/
├── __init__.py
├── .gitignore
├── gemini_api.py
├── pylingo.py
├── README.md
├── requirements.txt
├── __pycache__/
└── tests/
    ├── __init__.py
    └── test_gemini_api.py
```

## Dependencies

The project dependencies are listed in `requirements.txt`.
*Note: As of now, `requirements.txt` is empty. The primary dependency for interacting with the Gemini API is `google-generativeai`.*

```bash
pip install google-generativeai
```

## Modules

### `gemini_api.py`

This module is responsible for handling all direct interactions with the Google Gemini API. It encapsulates the logic for API key management, model initialization, and making requests to the Gemini service.

**Key Components:**

*   **`GeminiAPI` Class:**
    *   **`__init__(self)`:**
        *   Initializes the Gemini API configuration using `genai.configure()`. It attempts to retrieve the API key from the `GEMINI_API_KEY` environment variable.
        *   Instantiates a `GenerativeModel` object, specifically using the `'gemini-pro'` model.
    *   **`generate_text(self, prompt: str) -> str`:**
        *   Takes a `prompt` string as input.
        *   Sends the prompt to the configured Gemini model using `self.model.generate_content(prompt)`.
        *   Returns the generated text content from the model's response (`response.text`).
        *   Includes a basic `try-except` block to catch and report any exceptions during text generation.
    *   **`generate_text_with_image(self, prompt: str, image_path: str) -> str`:**
        *   *Placeholder function.* Currently returns a message indicating that image input is not fully supported or implemented. This function would typically involve handling image data (e.g., loading with PIL) and passing it to the Gemini model alongside the text prompt.
    *   **`chat(self) -> str`:**
        *   *Placeholder function.* Currently returns a message indicating that chat functionality is not fully supported or implemented. This function would typically manage a multi-turn conversational session with the Gemini model.

### `pylingo.py`

This is the main application module that utilizes the `gemini_api.py` to provide a simple command-line interface for text generation.

**Key Components:**

*   **`main()` Function:**
    *   Creates an instance of the `GeminiAPI` class.
    *   Defines a default `prompt` string.
    *   Calls the `api.generate_text()` method with the defined prompt to get a response from the Gemini model.
    *   Prints the received response to the console.
*   **Entry Point:**
    *   The `if __name__ == "__main__":` block ensures that the `main()` function is executed when `pylingo.py` is run directly as a script.

## Testing

Unit tests for the `gemini_api.py` module are located in `tests/test_gemini_api.py`.

To run tests:

```bash
pytest tests/
```
(Assuming `pytest` is used and installed)

## Development Guidelines

*   **Code Style:** Adhere to PEP 8 guidelines.
*   **Error Handling:** Implement robust error handling for API calls and other operations.
*   **Documentation:** Maintain clear and concise docstrings for all functions and classes.
*   **Testing:** Write unit tests for new features and bug fixes.
*   **API Key Security:** Always handle API keys securely, preferably via environment variables, and avoid hardcoding them.
