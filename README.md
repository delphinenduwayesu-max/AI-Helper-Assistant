# AI Study Assistant

<div align="center">

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

🤖 An intelligent study assistant powered by Google's Gemini AI that helps students with questions across multiple subjects.

</div>

## 🌟 Features

- 🤖 **AI-Powered Answers**: Leverages Google Gemini AI for comprehensive, context-aware responses
- 📚 **Knowledge Base**: Built-in Q&A database covering Science, English, History, Computers, and Mathematics
- 💬 **Interactive Chat Interface**: Clean, user-friendly Streamlit interface for seamless interaction
- 🔍 **Subject-Specific Guidance**: Supports multiple academic subjects with tailored responses
- 📊 **Usage Statistics**: Tracks questions asked and knowledge base size
- 🔄 **Smart Caching**: Caches responses to improve performance and reduce API calls
- 🎯 **Subject Detection**: Automatically identifies subject areas in questions
- 🛡️ **Fallback System**: Provides answers from knowledge base when AI is unavailable

## 📋 Table of Contents

- [Installation](#-installation)
- [Setup](#-setup)
- [Usage](#-usage)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [API Configuration](#-api-configuration)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- A Google Gemini API key (free tier available)

### Quick Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/delphinenduwayesu-max/AI-Helper-Assistant.git
   cd AI-Helper-Assistant
   ```

2. **Navigate to the project directory:**
   ```bash
   cd helperAi
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Setup

### API Configuration

1. **Get a Gemini API key:**
   - Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Create a new API key
   - Copy the key

2. **Configure the API key:**
   - Create a `.env` file in the project root
   - Add your API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```

### Environment Setup

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

## 🎯 Usage

### Method 1: Using Python directly

```bash
cd helperAi
streamlit run app.py
```

### Method 2: Using the batch file (Windows)

```bash
cd helperAi
run_app.bat
```

The application will open in your default browser at `http://localhost:8501`.

### How to Use

1. **Enable AI**: Toggle the "Enable AI" switch to use Gemini AI
2. **Select Subject**: Choose a subject for context (optional)
3. **Ask Questions**: Type your question in the input field
4. **Get Answers**: Receive AI-powered or knowledge base responses
5. **View Sources**: Responses are labeled as AI or Knowledge Base
6. **Clear History**: Use the "Clear Chat History" button when needed

## 🏗️ Project Structure

```
helperAi/
├── app.py                 # Main Streamlit application
├── ai_engine.py          # Gemini AI integration and caching
├── knowledge_base.py     # Knowledge base management and search
├── requirements.txt      # Python dependencies
├── run_app.bat          # Windows launcher script
├── .env                 # Environment variables (not included in repo)
├── README.md            # This file
└── data/
    └── quiz_data.json   # Pre-loaded Q&A data across multiple subjects
```

## 🔑 API Configuration

### Getting Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Get API Key"
4. Create a new API key or use an existing one
5. Copy the API key

### Setting Up the API Key

You can set up your API key in two ways:

#### Option 1: Environment Variable
```bash
export GEMINI_API_KEY=your_api_key_here
```

#### Option 2: .env File
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

## 🛠️ Features Explained

### AI Integration
- Uses Google Gemini 2.5 Flash model for fast, accurate responses
- Implements caching to reduce API calls and improve response time
- Includes retry logic for handling rate limits

### Knowledge Base
- Contains 50+ pre-loaded Q&A pairs across multiple subjects
- Implements similarity matching for finding relevant answers
- Provides subject-specific summaries when no exact match is found

### User Interface
- Clean, responsive Streamlit interface
- Toggle between AI and knowledge base modes
- Visual indicators for response sources
- Statistics tracking and display
- Subject filtering options

## 🚨 Troubleshooting

### Common Issues

**AI not working?**
- Check that your `.env` file contains the correct `GEMINI_API_KEY`
- Ensure the API key starts with "AIza"
- Verify you have internet connection
- Check that you've installed all dependencies

**App won't start?**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check that you're running from the correct directory
- Verify Python version is 3.8 or higher

**Fallback message appears frequently?**
- This means both AI and knowledge base couldn't find an exact answer
- Try rephrasing your question or providing more context
- The knowledge base is limited but growing

**Rate limiting issues?**
- The app includes retry logic for handling rate limits
- If issues persist, consider upgrading your Gemini API plan

### Error Messages

- **"AI service unavailable"**: API key not configured properly
- **"Rate limit exceeded"**: Too many requests in a short time
- **"Connection error"**: Check internet connection and API key validity

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Adding Knowledge Base Content

1. Open `data/quiz_data.json`
2. Add new Q&A pairs in the following format:
   ```json
   {
     "topic": "Subject Name",
     "question": "Your question here?",
     "answer": "Comprehensive answer here."
   }
   ```

### Feature Requests

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request with a clear description

### Bug Reports

Please create an issue with:
- Detailed description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment information

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📈 Statistics

- **Q&A Pairs**: 50+ across multiple subjects
- **Supported Subjects**: Science, English, History, Computers, Mathematics
- **AI Model**: Google Gemini 2.5 Flash
- **Framework**: Streamlit for web interface

## 🙏 Acknowledgments

- [Google AI Studio](https://aistudio.google.com/) for the Gemini API
- [Streamlit](https://streamlit.io/) for the web framework
- [Python](https://python.org/) community for the amazing ecosystem

## 📞 Support

For support, please open an issue in the GitHub repository or contact the maintainers.

---

<div align="center">

Made with ❤️ and Python

⭐ Star this repo if you find it helpful!

</div>