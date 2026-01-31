import streamlit as st
import edge_tts
import asyncio
import time

# --- 1. CONFIGURATION ---
st.set_page_config(page_title="Sumitplus Studio", page_icon="🎙️", layout="wide")

# --- 2. DASHBOARD CSS (Rich & Filled Look) ---
st.markdown("""
    <style>
    /* Global Background - Deep Grey Blue (Not Empty Black) */
    .stApp {
        background-color: #121212;
        color: #e0e0e0;
    }

    /* 1. TOP STATUS BAR */
    .status-bar {
        background: #1E1E1E;
        padding: 10px 20px;
        border-bottom: 1px solid #333;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 20px;
        border-radius: 8px;
    }
    .status-item { font-size: 14px; color: #888; }
    .status-active { color: #00FF00; font-weight: bold; }

    /* 2. CONTAINERS (Cards) */
    .css-1r6slb0, .css-12oz5g7 {
        padding: 0;
    }
    .dashboard-card {
        background-color: #1E1E1E;
        border: 1px solid #333;
        border-radius: 10px;
        padding: 20px;
        height: 100%;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }

    /* 3. HEADERS */
    h3 {
        color: #FFD700 !important; /* Gold Headers */
        font-size: 18px !important;
        margin-top: 0 !important;
        border-bottom: 1px solid #333;
        padding-bottom: 10px;
    }

    /* 4. INPUT AREA */
    .stTextArea textarea {
        background-color: #121212 !important;
        border: 1px solid #444 !important;
        color: #fff !important;
        height: 300px; /* Fixed Height */
    }
    
    /* 5. BIG GOLD BUTTON */
    div.stButton > button {
        background: linear-gradient(180deg, #FFD700 0%, #FFC000 100%);
        color: black;
        font-weight: bold;
        border: none;
        width: 100%;
        padding: 15px;
        font-size: 18px;
        margin-top: 10px;
        border-radius: 5px;
    }
    div.stButton > button:hover {
        opacity: 0.9;
    }

    /* Branding */
    .brand-logo {
        font-size: 24px;
        font-weight: 900;
        color: #FFD700;
        letter-spacing: 1px;
    }
    
    /* Hide Default UI */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- 3. TOP BAR (FILLING THE SPACE) ---
st.markdown("""
    <div class="status-bar">
        <div class="brand-logo">SUMITPLUS STUDIO</div>
        <div class="status-item">System Status: <span class="status-active">● ONLINE</span></div>
        <div class="status-item">Server: <b>Asia-Mumbai</b></div>
        <div class="status-item">Version: <b>2.0 Pro</b></div>
    </div>
""", unsafe_allow_html=True)

# --- 4. MAIN LAYOUT (2 COLUMNS) ---
col_left, col_right = st.columns([2, 1], gap="medium")

# === LEFT COLUMN: SCRIPT EDITOR ===
with col_left:
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown("### 📝 Script Editor")
    
    text_area = st.text_area("", placeholder="Paste your script here...", height=400, label_visibility="collapsed")
    
    # Character Count Stats
    st.caption(f"📊 Characters: {len(text_area)} | ⏱️ Est. Duration: {round(len(text_area)/15, 1)} sec")
    st.markdown('</div>', unsafe_allow_html=True)

# === RIGHT COLUMN: CONTROLS (ALWAYS VISIBLE) ===
with col_right:
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.markdown("### 🎛️ Audio Controls")
    
    # 1. Voice
    st.markdown("**Voice Model**")
    voice_options = {
        "🇮🇳 Hindi - Swara (Female)": "hi-IN-SwaraNeural",
        "🇮🇳 Hindi - Madhur (Male)": "hi-IN-MadhurNeural",
        "🇺🇸 US - Aria (Viral)": "en-US-AriaNeural",
        "🇺🇸 US - Guy (MrBeast)": "en-US-GuyNeural",
        "🇺🇸 US - Christopher": "en-US-ChristopherNeural",
        "🇬🇧 UK - Libby": "en-GB-LibbyNeural",
        "🇮🇳 Tamil - Pallavi": "ta-IN-PallaviNeural",
        "🇮🇳 Marathi - Aarohi": "mr-IN-AarohiNeural"
    }
    selected_voice = st.selectbox("Choose Voice", list(voice_options.keys()), label_visibility="collapsed")
    voice_code = voice_options[selected_voice]
    
    st.markdown("---")
    
    # 2. Sliders
    st.markdown("**Fine Tuning**")
    speed = st.slider("⚡ Speed", -50, 50, 0, format="%d%%")
    pitch = st.slider("🎼 Pitch", -50, 50, 0, format="%dHz")
    volume = st.slider("🔊 Volume", -50, 50, 0, format="%d%%")
    
    rate_str = f"{'+' if speed >= 0 else ''}{speed}%"
    pitch_str = f"{'+' if pitch >= 0 else ''}{pitch}Hz"
    volume_str = f"{'+' if volume >= 0 else ''}{volume}%"
    
    st.markdown("---")
    
    # 3. Action Button
    generate_btn = st.button("🚀 RENDER AUDIO")
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- 5. LOGIC & OUTPUT (BOTTOM SECTION) ---
if generate_btn:
    if not text_area.strip():
        st.error("⚠️ Script box is empty!")
    else:
        # Full Width Output Area
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="dashboard-card" style="text-align:center;">', unsafe_allow_html=True)
        
        with st.spinner("Processing High-Quality Audio..."):
            try:
                # Async Generation
                async def generate_audio():
                    communicate = edge_tts.Communicate(text_area, voice_code, rate=rate_str, pitch=pitch_str, volume=volume_str)
                    await communicate.save("sumitplus_dashboard.mp3")
                
                asyncio.run(generate_audio())
                
                st.success("✅ Audio Generated Successfully!")
                
                with open("sumitplus_dashboard.mp3", "rb") as f:
                    audio_bytes = f.read()
                
                # Player
                st.audio(audio_bytes, format="audio/mp3")
                
                # Download
                timestamp = int(time.time())
                st.download_button(
                    label="📥 Download MP3",
                    data=audio_bytes,
                    file_name=f"Sumitplus_{timestamp}.mp3",
                    mime="audio/mp3",
                    use_container_width=True
                )
                
            except Exception as e:
                st.error(f"Error: {e}")
        st.markdown('</div>', unsafe_allow_html=True)