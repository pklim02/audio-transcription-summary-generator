# Audio Transcription & Summary App

![App Screenshot](audio-transcription-summary.png)

A Streamlit application that transcribes audio files and generates summaries using OpenAI.

**Architecture:**
- **Audio Transcription**: OpenAI Whisper API
- **Text Summarization**: OpenAI GPT-3.5-turbo

## 🚀 Setup Instructions

### 1. Clone or Navigate to the Project
```bash
cd audio-transcription-summary-generator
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

#