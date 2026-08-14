import streamlit as st
import os
from audio_analyzer import analyze_audio
from lyrics_client import fetch_lyrics
from tinytag import TinyTag

st.set_page_config(page_title="BeatIt | AI Music Analysis", page_icon="🎵", layout="wide")

@st.cache_data(show_spinner=False)
def process_audio(file_bytes, file_name):
    temp_path = f"temp_{file_name}"
    with open(temp_path, "wb") as f:
        f.write(file_bytes)
        
    analysis = None
    title = ""
    artist = ""
    
    # Try to extract ID3 metadata
    try:
        tag = TinyTag.get(temp_path)
        title = tag.title if tag.title else ""
        artist = tag.artist if tag.artist else ""
    except Exception:
        pass
        
    # Run librosa analysis
    try:
        analysis = analyze_audio(temp_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
            
    return analysis, title, artist

# Custom CSS for modern, dark-themed, glassmorphic UI
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');
    
    :root {
        --primary: #9d4edd;
        --secondary: #ff758f;
        --bg-color: #0b090a;
        --card-bg: rgba(22, 26, 29, 0.7);
        --text-color: #f8f9fa;
        --accent: #ffb703;
    }
    
    .stApp {
        background-color: var(--bg-color);
        background-image: radial-gradient(circle at 15% 50%, rgba(157, 78, 221, 0.08), transparent 25%),
                          radial-gradient(circle at 85% 30%, rgba(255, 117, 143, 0.08), transparent 25%);
        color: var(--text-color);
        font-family: 'Inter', sans-serif;
    }
    
    h1, h2, h3, h4 {
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        letter-spacing: -0.5px;
    }
    
    .main-header {
        font-size: 4rem;
        background: -webkit-linear-gradient(45deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        padding-bottom: 0;
    }
    
    .sub-header {
        color: #adb5bd;
        font-weight: 300;
        margin-top: -10px;
        margin-bottom: 30px;
    }
    
    .glass-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .metric-value {
        font-size: 28px;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #f8f9fa, #ced4da);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-top: 5px;
    }
    
    .metric-label {
        font-size: 12px;
        color: var(--primary);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
    }
    
    .structure-list {
        list-style-type: none;
        padding-left: 0;
    }
    
    .structure-list li {
        padding: 8px 0;
        border-bottom: 1px solid rgba(255,255,255,0.05);
        color: #e9ecef;
        font-size: 15px;
    }
    
    .structure-list li:last-child {
        border-bottom: none;
    }
    
    .lyrics-box {
        font-size: 15px;
        line-height: 2.0;
        color: #e9ecef;
        font-weight: 300;
        height: 350px;
        overflow-y: auto;
        padding-right: 15px;
        white-space: pre-wrap;
    }
    
    .lyrics-box::-webkit-scrollbar {
        width: 6px;
    }
    .lyrics-box::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.1);
        border-radius: 4px;
    }
    .lyrics-box::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.15);
        border-radius: 4px;
    }
    .lyrics-box::-webkit-scrollbar-thumb:hover {
        background: rgba(255, 255, 255, 0.3);
    }
    
    /* Hide Streamlit components branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">BeatIt</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Instantly decode the DNA of any track with AI.</p>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Drop your MP3 or WAV file here", type=["mp3", "wav"])

if uploaded_file is not None:
    with st.spinner("Extracting sonic features..."):
        try:
            analysis, track_title, track_artist = process_audio(uploaded_file.getvalue(), uploaded_file.name)
            
            if analysis is None:
                st.error("Error analyzing audio. Please try another file.")
                st.stop()
                
            st.markdown("### Sonic Profile")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f'<div class="glass-card"><div class="metric-label">Tempo</div><div class="metric-value">{analysis["tempo"]} <span style="font-size:16px; font-weight:400; color:#adb5bd;">BPM</span></div></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="glass-card"><div class="metric-label">Key</div><div class="metric-value">{analysis["key"]}</div></div>', unsafe_allow_html=True)
                
            with col2:
                st.markdown(f'<div class="glass-card"><div class="metric-label">Genre</div><div class="metric-value" style="font-size: 22px;">{analysis["genre"]}</div></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="glass-card"><div class="metric-label">Mood</div><div class="metric-value" style="font-size: 22px;">{analysis["mood"]}</div></div>', unsafe_allow_html=True)
                
            with col3:
                instruments_str = "<br>".join(analysis["instruments"])
                st.markdown(f'<div class="glass-card" style="height: 235px;"><div class="metric-label">Detected Instruments</div><div class="metric-value" style="font-size: 18px; line-height: 1.5; margin-top: 15px;">{instruments_str}</div></div>', unsafe_allow_html=True)
                
            col_left, col_right = st.columns([1, 2])
            
            with col_left:
                st.markdown("### Estimated Structure")
                structure_html = "".join([f"<li>{s}</li>" for s in analysis["structure"]])
                st.markdown(f'<div class="glass-card"><ul class="structure-list">{structure_html}</ul></div>', unsafe_allow_html=True)
                
            with col_right:
                st.markdown("### Lyrics")
                
                search_col1, search_col2 = st.columns(2)
                with search_col1:
                    title_input = st.text_input("Song Title", value=track_title, key="title_input")
                with search_col2:
                    artist_input = st.text_input("Artist (Optional)", value=track_artist, key="artist_input")
                    
                if st.button("Find Lyrics", type="primary"):
                    with st.spinner("Searching for lyrics..."):
                        lyrics_data = fetch_lyrics(title_input, artist_input)
                        
                        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                        if "error" in lyrics_data:
                            st.markdown(f'<div class="lyrics-box" style="display: flex; align-items: center; justify-content: center; text-align: center; color: #adb5bd;">{lyrics_data["error"]}</div>', unsafe_allow_html=True)
                        else:
                            st.markdown(f'<div class="lyrics-box">{lyrics_data["plainLyrics"]}</div>', unsafe_allow_html=True)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")
