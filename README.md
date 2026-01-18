# GeoAI Career Mentor 🌍🤖

**GeoAI Career Mentor** is an intelligent chatbot designed to assist **Geoscientists** (Geologists, Geophysicists, etc.) in transitioning their careers towards **Data Science and Artificial Intelligence**. 

Leveraging the strong mathematical and physical background typical of geoscientists, this assistant provides personalized, context-aware advice on how to translate domain expertise into tech skills.

## 🚀 Features

-   **Specialized Persona:** The AI acts as a senior mentor, focusing on transferable skills like Linear Algebra, Logic, and Physical Modeling.
-   **Context-Aware Memory:** Built with LangChain's `RunnableWithMessageHistory`, the bot remembers previous interactions within the session to provide coherent follow-up answers.
-   **Multi-Provider Support:** Seamlessly switch between **Google Gemini** and **Groq** (Llama 3, Mixtral, etc.) models.
-   **Robust Architecture:** Implements industry-standard patterns with decoupled clients, centralized configuration, and error handling.

## 🛠️ Tech Stack

-   **Python 3.10+**
-   **[LangChain](https://www.langchain.com/)**: Core framework for LLM orchestration and memory management.
-   **Google Generative AI (Gemini)**: One of the supported LLM backends.
-   **Groq**: Supported backend for high-speed inference (Llama 3, etc.).
-   **Python-dotenv**: Environment variable management.

## 📂 Project Structure

```text
.
├── chatbot.py      # Main logic for chain construction and memory management
├── clients.py      # Factory pattern for initializing LLM clients (Google/Groq)
├── constants.py    # Model definitions and API key mappings
├── main.py         # Entry point for the CLI application
├── prompts.py      # Prompt templates for the Mentor Persona and Contextualization
├── utils.py        # Utilities for validation and environment loading
├── requirements.txt
└── .env.example
```

## ⚡ Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/geoai-career-mentor.git
cd geoai-career-mentor
```

### 2. Set up the Environment
It is recommended to use a virtual environment:
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configure Credentials
Copy the example environment file:
```bash
cp .env.example .env
```
Open `.env` and add your API keys:
```ini
GOOGLE_API_KEY=your_google_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the Mentor
```bash
python main.py
```
*Start chatting! Type `exit` to close the session.*

## 🧠 How it Works

1.  **Input Processing:** The user's input is first processed by a **Contextualization Chain** which rewrites the query to be standalone if necessary, based on chat history.
2.  **LLM Execution:** The standalone query is sent to the configured LLM (Gemini or Groq) wrapped in a specific **Mentor Persona Prompt**.
3.  **Memory:** The `ChatMessageHistory` stores the interaction, allowing the bot to reference previous questions (e.g., "Tell me more about the MLOps opportunity you mentioned").

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
