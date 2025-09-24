# Xero App

This project is a Python application that uses [uv](https://github.com/encode/uv) for running asynchronous code. Authentication is handled via client credentials (key and secret).

## Setup Instructions

1. **Clone the repository:**
    ```bash
    git clone <repo-url>
    cd xero_app
    ```

2. **Install dependencies:**
    ```bash
    uv pip install -r requirements.txt
    ```

3. **Configure environment variables:**
    
    - Setup env file
        ```bash
        cp .env_example .env
        ```

    - Update your `.env` file with your client credentials:
      ```
      XERO_CLIENT_ID ==your_client_key
      XERO_CLIENT_SECRET=your_client_secret
      ```
    - Ask Santhoshkumar Kotteeswaran for secrets

4. **Run the application:**
    ```bash
    uv run main.py
    ```