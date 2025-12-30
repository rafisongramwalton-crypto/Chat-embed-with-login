# Login-chat_embed

This project demonstrates a simple web application with a login page and a chat interface embedded with the Walton AI Chat Assistant.

## Setup Instructions

Follow these steps to get the project up and running on your local machine.

### 1. Create and Activate Virtual Environment

It is highly recommended to use a virtual environment to manage project dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

Once the virtual environment is activated, install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Configure Chat Widget

Before running the application, you need to configure the chat widget to connect to your AnythingLLM instance.

Edit the `frontend/home.html` file and update the `anythingLLMEmbed` JavaScript object within the `<script>` tag:

*   **`id`**: Change `"caa7b050-bced-4fed-a03a-a5248280f85c"` to the **Embed ID** of your specific AnythingLLM workspace. You can find this in your AnythingLLM instance's settings for the workspace you want to embed.
*   **`apiUrl`**: Ensure this points to the correct API endpoint of your AnythingLLM instance (e.g., `http://your-anythingllm-host:3001/api/embed`).
*   **`scriptSrc`**: Ensure this points to the correct location of the AnythingLLM chat widget script (e.g., `http://your-anythingllm-host:3000/embed/anythingllm-chat-widget.min.js`).

## Running the Project

### 1. Start AnythingLLM Backend (Prerequisite)

This project embeds a chat widget that connects to a separate AnythingLLM instance. **You must have your main AnythingLLM project running in the background** before starting this application.

Refer to the official AnythingLLM documentation for instructions on how to set up and run your AnythingLLM instance. A common way to run it in the background might be using `npm start &` or similar, depending on your AnythingLLM setup.

### 2. Run This Application

After ensuring your AnythingLLM backend is active, you can start this application:

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8002
```

### 3. Access the Application

Once this application is running, you can access it in your web browser:

*   **Login Page**: Navigate to `http://localhost:8002/login`
*   **Chat Page (after login)**: After logging in, you will be redirected to the chat interface.

Enjoy your Walton AI Chat Assistant!