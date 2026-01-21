import streamlit as st
import os
from typing import Optional
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(
    page_title="Audio Transcription & Summary",
    page_icon="🔊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


class APIManager:
    """Manages API key validation."""
    
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
    
    def is_configured(self) -> bool:
        """Check if OpenAI API key is configured."""
        return bool(self.openai_key)


class AudioProcessor:
    """Handles audio file processing and transcription using OpenAI Whisper."""
    
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
    
    def validate_audio(self, audio_file) -> tuple[bool, Optional[str]]:
        """Validate audio file size and duration."""
        if audio_file is None:
            return False, "No file uploaded"
        
        # Check file size (15 min audio ~15-30MB depending on quality)
        max_size_mb = 50
        file_size_mb = audio_file.size / (1024 * 1024)
        
        if file_size_mb > max_size_mb:
            return False, f"File too large ({file_size_mb:.1f}MB). Max: {max_size_mb}MB"
        
        return True, None
    
    def process(self, audio_file) -> str:
        """Process audio file and return transcription using OpenAI Whisper."""
        try:
            if not self.openai_key:
                raise Exception("OpenAI API key not configured")
            
            # Initialize client and transcribe
            client = OpenAI(api_key=self.openai_key)
            audio_file.seek(0)
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
            return transcription.text
                
        except Exception as e:
            raise Exception(f"Transcription failed: {str(e)}")


class SummaryGenerator:
    """Generates structured summaries using OpenAI GPT."""
    
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
    
    def generate(self, transcription: str) -> dict:
        """Generate structured summary using OpenAI GPT-3.5-turbo."""
        try:
            if not self.openai_key:
                raise Exception("OpenAI API key not configured")
            
            # Initialize OpenAI client
            client = OpenAI(api_key=self.openai_key)
            
            # Create prompt for GPT
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that creates concise summaries and extracts key points from transcriptions."},
                    {"role": "user", "content": f"""Please analyze this transcription and provide:
1. A brief summary (2-3 sentences)
2. 3-5 key points

Transcription:
{transcription}

Format your response as:
SUMMARY: [your summary here]
KEY POINTS:
- [point 1]
- [point 2]
- [point 3]
etc."""}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            content = response.choices[0].message.content
            
            # Parse the response
            summary = ""
            key_points = []
            
            if "SUMMARY:" in content:
                parts = content.split("KEY POINTS:")
                summary = parts[0].replace("SUMMARY:", "").strip()
                
                if len(parts) > 1:
                    points_text = parts[1].strip()
                    key_points = [line.strip("- ").strip() for line in points_text.split("\n") if line.strip().startswith("-")]
            else:
                summary = content
            
            return {
                "summary": summary,
                "key_points": key_points
            }
                
        except Exception as e:
            raise Exception(f"Summary generation failed: {str(e)}")


class AudioSummarizerUI:
    """Main UI controller for the audio summarization app."""
    
    def __init__(self):
        self.api_manager = APIManager()
        self._apply_dark_theme()
    
    def _apply_dark_theme(self):
        """Apply custom dark theme styling."""
        st.markdown("""
            <style>
            .stApp {
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f1419 100%);
                min-height: 100vh;
            }
            .upload-section {
                background: linear-gradient(145deg, #262637 0%, #1e1e2d 100%);
                padding: 2rem;
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            }
            .output-section {
                background: linear-gradient(145deg, #262637 0%, #1e1e2d 100%);
                padding: 2rem;
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                min-height: 300px;
            }
            .stButton>button {
                width: 100%;
                background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #0f172a 100%);
                color: #ffffff !important;
                border-radius: 8px;
                border: none;
                padding: 1rem 2rem;
                font-weight: 600;
                font-size: 1.1rem;
                text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
                transition: all 0.3s ease;
                box-shadow: 0 4px 15px 0 rgba(15, 23, 42, 0.6);
            }
            .stButton>button:hover {
                background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 50%, #1e3a8a 100%);
                color: #ffffff !important;
                box-shadow: 0 6px 20px 0 rgba(30, 58, 138, 0.7);
                transform: translateY(-2px);
            }
            div[data-testid="column"] {
                display: flex;
                flex-direction: column;
                align-items: center;
            }
            h1, h2, h3 {
                color: #e0e0e0;
                font-weight: 600;
            }
            .stSelectbox, .stFileUploader {
                background-color: rgba(255, 255, 255, 0.05);
                border-radius: 8px;
            }
            </style>
        """, unsafe_allow_html=True)
    
    def render_header(self):
        """Render app header."""
        st.markdown("<h1 style='text-align: center;'>Audio Transcription & Summary</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #b0b0b0; font-size: 1.1rem;'>Convert audio files to structured text summaries</p>", unsafe_allow_html=True)
        st.markdown("---")
    
    def render_system_status(self):
        """Display system configuration status."""
        if not self.api_manager.is_configured():
            st.error("OpenAI API key not configured. Add to `.env` file.")
            st.code("OPENAI_API_KEY=your_openai_key")
            st.info("Get OpenAI key: https://platform.openai.com/api-keys")
            return False
        
        st.success("✓ OpenAI API configured")
        st.caption("Transcription: OpenAI Whisper | Summarization: GPT-3.5-turbo")
        
        return True
    
    def render_input_section(self) -> Optional[object]:
        """Render audio file upload section."""
        st.markdown("### Input")
        
        uploaded_file = st.file_uploader(
            "Upload Audio File (Max 15 minutes)",
            type=["mp3", "wav"],
            help="Supported formats: MP3, WAV"
        )
        
        if uploaded_file:
            st.audio(uploaded_file, format=f"audio/{uploaded_file.name.split('.')[-1]}")
            st.caption(f"{uploaded_file.name} • {uploaded_file.size / 1024:.1f} KB")
        
        return uploaded_file
    
    def render_output_section(self, result: Optional[dict] = None):
        """Render summary output section."""
        st.markdown("### Output")
        
        if result:
            st.markdown("**Transcription:**")
            st.text_area("", value=result.get("transcription", ""), height=150, disabled=True)
            
            st.markdown("**Summary:**")
            st.text_area("", value=result.get("summary", ""), height=150, disabled=True)
            
            if result.get("key_points"):
                st.markdown("**Key Points:**")
                for point in result["key_points"]:
                    st.markdown(f"- {point}")
        else:
            st.info("Upload an audio file and click 'Process' to generate summary")
    
    def run(self):
        """Main application loop."""
        self.render_header()
        
        # Center content in a container
        col1, col2, col3 = st.columns([1, 3, 1])
        
        with col2:
            # System status
            if not self.render_system_status():
                return
            
            st.markdown("---")
            
            # Input section
            audio_file = self.render_input_section()
            
            # Process button
            st.markdown("<div style='margin: 1.5rem 0;'></div>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; color: #808080; font-size: 0.85rem; margin-bottom: 0.5rem;'>Limit 200MB per file</p>", unsafe_allow_html=True)
            
            if st.button("Process Audio", use_container_width=True):
                if audio_file:
                    processor = AudioProcessor()
                    is_valid, error = processor.validate_audio(audio_file)
                    
                    if not is_valid:
                        st.error(error)
                    else:
                        try:
                            with st.spinner("Transcribing audio with OpenAI Whisper..."):
                                # Step 1: Transcribe audio
                                transcription = processor.process(audio_file)
                            
                            with st.spinner("Generating summary with OpenAI GPT..."):
                                # Step 2: Generate summary with OpenAI
                                summary_generator = SummaryGenerator()
                                summary_data = summary_generator.generate(transcription)
                            
                            # Store results
                            st.session_state.result = {
                                "transcription": transcription,
                                "summary": summary_data.get("summary", ""),
                                "key_points": summary_data.get("key_points", [])
                            }
                            
                            st.success("Processing complete!")
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                            st.session_state.result = None
                else:
                    st.warning("Please upload an audio file first")
            
            st.markdown("---")
            
            # Output section
            if "result" not in st.session_state:
                st.session_state.result = None
            self.render_output_section(st.session_state.result)


if __name__ == "__main__":
    app = AudioSummarizerUI()
    app.run()
