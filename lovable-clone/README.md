# Lovable Agent Clone

This project is a Python-based clone of the Lovable AI agent, built using the Gemini SDK. The agent is designed to create and modify web applications through a conversational interface, leveraging a powerful set of tools for file manipulation, web interaction, and code generation.

## Features

*   **Conversational AI:** Interact with the agent using natural language to build and modify web applications.
*   **Tool-Powered:** The agent can use a variety of tools to perform tasks like reading and writing files, searching the web, and more.
*   **Gemini-Powered:** Built on top of the Google Gemini SDK for powerful language understanding and generation.
*   **Extensible:** Easily add new tools and capabilities to the agent.

## Getting Started

### Prerequisites

*   Python 3.7+
*   A Google Gemini API key. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/lovable-clone.git
    cd lovable-clone
    ```

2.  **Create a virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set your Gemini API key:**
    ```bash
    export GEMINI_API_KEY="YOUR_API_KEY"
    ```

### Running the Agent

To start the agent, run the following command from the root of the `lovable-clone` directory:

```bash
python -m src.agent
```

You can then start interacting with the agent in your terminal.

## Project Structure

*   `src/agent.py`: The main script for the agent, containing the core logic for the conversational AI.
*   `tools/`: A directory containing the Python implementations of the tools that the agent can use.
*   `system_prompt.txt`: The system prompt that defines the agent's persona and capabilities.
*   `requirements.txt`: A list of the Python dependencies for the project.
*   `README.md`: This file.

## How it Works

The agent uses the Gemini SDK's function calling feature to interact with the tools. When the user gives a prompt, the agent sends it to the Gemini model along with the available tools. The model can then choose to call one or more tools to fulfill the user's request. The agent executes the tool calls and sends the results back to the model, which then generates a response to the user.
