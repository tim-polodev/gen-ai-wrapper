# Gen AI Server

This is a FastAPI-based server that provides a unified interface to interact with multiple generative AI models, including Gemini, Perplexity, and Deepseek.

## Features

-   Interact with multiple generative AI models through a single API.
-   Supports Gemini, Perplexity, and Deepseek.
-   Secure endpoints with JWT authentication (middleware placeholder included).
-   Asynchronous processing for non-blocking API calls.
-   Rate limiting to prevent abuse (default: 5 requests per minute per IP).

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

-   Python 3.8+
-   `uv` (or `pip`) for package management.

### Installation

1.  **Clone the repository:**
    ```sh
    git clone <your-repository-url>
    cd gen-ai-server
    ```

2.  **Create a virtual environment:**
    ```sh
    python -m venv .venv
    source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    It is recommended to use `uv`.
    ```sh
    uv pip install -r requirements.txt
    ```
    Alternatively, you can use `pip`:
    ```sh
    pip install -r requirements.txt
    ```
    *Note: You will need to create the `requirements.txt` file first. You can do this by running `uv pip freeze > requirements.txt` after installing the packages below.*

    Required packages:
    ```sh
    uv pip install fastapi uvicorn python-dotenv google-generativeai deepseek httpx slowapi
    ```

### Environment Variables

Create a `.env` file in the root of the project and add the following environment variables. These are your secret API keys for the different AI services.

```
GEMINI_API_KEY="your_gemini_api_key"
PERPLEXITY_API_KEY="your_perplexity_api_key"
DEEPSEEK_API_KEY="your_deepseek_api_key"
```

## Running the Application

To run the FastAPI application, use `uvicorn`. This command will start the server on port 8080 and enable auto-reloading.

```sh
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

The application will be available at `http://localhost:8080`.

## API Endpoints

### Send Prompt to an AI Model

-   **Endpoint:** `/api/ai/:AIModelName/ask`
-   **Method:** `POST`
-   **URL Params:**
    -   `AIModelName`: The name of the AI provider. Can be `gemini`, `perplexity`, or `deepseek`.
-   **Headers:**
    -   `Authorization`: `Bearer <your_jwt_token>` (Note: The JWT validation is currently a placeholder and not enforced).
-   **Body Payload:**
    ```json
    {
      "prompt": "Your question or prompt for the AI",
      "model": "the-specific-ai-model-name"
    }
    ```
-   **Rate Limit:** This endpoint is rate-limited to 5 requests per minute per IP address. If you exceed the limit, you will receive a `429 Too Many Requests` response.

#### Example Request with `curl`

Here's how you can send a request to the Gemini model:

```sh
curl -X 'POST' \
  'http://localhost:8080/api/ai/gemini/ask' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "prompt": "Write a short story about a robot who discovers music.",
  "model": "gemini-1.5-flash"
}'
```

## Project Structure

```
.
├── .venv/
├── middlewares/
│   ├── __init__.py
│   └── auth_middleware.py
├── routers/
│   ├── __init__.py
│   └── ai_router.py
├── services/
│   ├── __init__.py
│   └── ai_service.py
├── utils/
│   ├── __init__.py
│   └── rate_limiter.py
├── .env
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```
