
# 🤖 MoodAI – Personality-Based AI Chatbot

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq_API-F55036?style=for-the-badge&logo=groq&logoColor=white)
![GPT OSS](https://img.shields.io/badge/LLM-GPT--OSS_120B-412991?style=for-the-badge)

---

MoodAI is an interactive AI-powered chatbot built with Python, Streamlit, LangChain, and Groq. It allows users to interact with an AI assistant that responds using different personalities: Angry, Funny, and Sad.

## ✨ Features

- Angry Mode – Bold, sarcastic, and humorous responses.
- Funny Mode – Witty, playful, and entertaining conversations.
- Sad Mode – Gentle, empathetic, and thoughtful responses.
- Context-aware conversations using chat history.
- Dynamic personality switching.
- Clear conversation functionality.
- Real-time AI responses powered by Groq.
- Modern dark-themed Streamlit interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | LLM integration and message management |
| Groq API | AI inference |
| GPT-OSS 120B | Language model |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
MoodAI/
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saif-se92/MoodAI.git
cd MoodAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/keys).

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎭 Available Personalities

| Mode | Personality |
|---|---|
| 😡 Angry | Sarcastic, bold, and entertaining |
| 😂 Funny | Humorous, witty, and playful |
| 😢 Sad | Emotional, gentle, and empathetic |

## 🧠 How It Works

1. The user selects an AI personality.
2. MoodAI loads the corresponding system prompt.
3. The user enters a message.
4. LangChain sends the system prompt and conversation history to the Groq-powered language model.
5. The model generates a response based on the selected personality.
6. The conversation is stored in Streamlit session state to maintain context.

## 🔐 Security

- Keep your Groq API key private.
- Never upload your `.env` file to GitHub.
- Add `.env` to `.gitignore`.

## 🚀 Future Improvements

- Add more AI personalities.
- Add voice input and text-to-speech.
- Add persistent chat history.
- Allow users to customize their own personalities.
- Add model selection options.
- Improve error handling and API usage monitoring.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/saif-se92)

LinkedIn: [Your LinkedIn Profile](https://www.linkedin.com/in/saifullah-haider-ai-software-engineer/)

## ⭐ Support

If you find this project interesting, consider giving it a star ⭐ on GitHub!

---

*Built with Python, LangChain, Streamlit, and Groq.*
