# 🤖 Simple Python CLI Chat

<div align="center">
   <img src="./assets/simple-python-cli-chat-header.png" alt="Simple Python CLI Chat Header" />
</div>

<div align="center">
   <img src="https://img.shields.io/badge/python-3.13+-blue.svg" alt="Python">
   <img src="https://img.shields.io/badge/OpenAI-GPT--3.5-green.svg" alt="OpenAI">
   <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License">
</div>

A conversational AI chatbot built with Python and OpenAI's GPT-3.5 API. This CLI application demonstrates function
calling, conversation management, and token cost tracking.

## ✨ Features

- 💬 **Interactive Chat Interface**: Continuous conversation loop with context retention
- 🔧 **Function Calling**: Intelligent conversation termination using OpenAI's function calling
- 💰 **Cost Tracking**: Real-time token usage and cost calculation
- 🎯 **Smart Exit**: Both manual (`exit`/`quit`) and AI-detected conversation ending

## 🛠️ Technologies Used

- **Python 3.13**
- **OpenAI API** (GPT-3.5-turbo or GPT-4-turbo-preview)
- **python-dotenv** for environment management

## 📋 Prerequisites

- Python 3.13 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/gabrielizalo/simple-python-cli-chat.git
   cd simple-python-cli-chat
   ```

2. Create a virtual environment (recommended)
   ```bash
   python -m venv venv
   ```

   ```bash
   # On Windows
   venv\Scripts\activate
   ```

   ```bash
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables

   ```bash
   # Copy the example file
   cp .env.example .env

   # Edit .env and add your OpenAI API and HYPERSKILL BASE URL keys
   # OPENAI_API_KEY=sk-your-actual-key-here
   # HYPERSKILL_BASE_URL=https://api.openai.com/v1
   ```

## 💻 Usage

Run the chatbot:

```bash
python main.py
```

Conversation example:

<img src="./assets/example.png" alt="Conversation example" width="496" height="478" />

To exit naturally say goodbye (AI will detect and call end_conversation).

## 🧠 Key Concepts Demonstrated

1. OpenAI Chat Completions API: Making requests with system/user/assistant roles
2. Function Calling: Defining and handling tool calls from the model
3. Conversation State Management: Maintaining message history for context
4. Cost Calculation: Tracking input/output tokens and computing costs
5. Environment Configuration: Secure API key management with dotenv

## 🎓 About This Project

This project was developed as part of the **[AI Engineer Bootcamp](https://go.hyperskill.org/ai-engineer-bootcamp)**
curriculum, demonstrating foundational skills in:

- Working with LLM APIs
- Implementing function calling
- Building conversational AI applications
- Managing API costs and tokens

![](./assets/achievement.png)

## 📝 License

This project is open source and available under the [MIT LICENSE](./LICENSE.txt).

## 👤 Author

**Gabriel Porras**

- GitHub: https://github.com/gabrielizalo
- LinkedIn: https://linkedin.com/in/gabrielizalo
- Header Robot by [Mohamed Nohassi](https://unsplash.com/@coopery)
  on [Unsplash](https://unsplash.com/photos/a-white-robot-with-blue-eyes-and-a-laptop--0xMiYQmk8g?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText)
- Header Background by [Conny Schneider](https://unsplash.com/@choys_)
  on [Unsplash](https://unsplash.com/photos/a-blue-background-with-lines-and-dots-xuTJZ7uD7PI?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText)
