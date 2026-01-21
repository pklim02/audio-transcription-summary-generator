# Audio Transcription & Summary App

![App Screenshot](audio-transcription-summary.png)

A Streamlit application that transcribes audio files and generates summaries using OpenAI.

**Architecture:**
- **Audio Transcription**: OpenAI Whisper API
- **Text Summarization**: OpenAI GPT-3.5-turbo

## 🚀 Setup Instructions

### 1. Clone or Navigate to the Project
```bash
cd synthetic_dataset_generator
```

### 2. Create and Activate Virtual Environment

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

1. Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=sk-proj-your_actual_openai_key_here
   ```

2. **Where to get API key:**
   - **OpenAI API Key**: https://platform.openai.com/api-keys

**Note:** Only OpenAI API key is required. All processing is done via OpenAI's cloud API.

### 5. Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 💻 System Requirements

- **RAM**: 4GB minimum
- **Disk**: 1GB free space
- **OS**: Windows, macOS, or Linux
- **Internet**: Required for OpenAI API calls

## ✨ Features

- **Audio Transcription**: Upload MP3/WAV files (up to 15 minutes)
- **AI Summarization**: Get concise summaries with key points
- **Cloud-based Processing**: Fast and reliable OpenAI API
- **Modern UI**: Dark theme with smooth, futuristic design
- **Simple Setup**: No GPU or heavy dependencies required

## 🔒 Security Notes

- The `.env` file is automatically ignored by git (see `.gitignore`)
- Never commit your `.env` file or share your API keys
- Audio files and transcripts are processed via OpenAI's secure API

## 📦 Project Structure

```
synthetic_dataset_generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies (PyTorch, Transformers, etc.)
├── .env                # Your OpenAI API key (not committed)
├── .gitignore         # Git ignore rules
├── .cursorignore      # Cursor IDE ignore rules
├── README.md          # This file
└── venv/              # Virtual environment (not committed)
```

## 🛠️ Development

To add new dependencies:
```bash
pip install package-name
pip freeze > requirements.txt
```

## 📝 License

MIT License
