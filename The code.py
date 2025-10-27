import json
import streamlit as st

st.title("🕉️ Rig Veda Mantra Visualizer")
st.write("Experience ancient mantras through sight and sound")

# Load the JSON file
with open('/home/sreeja/Documents/RigVeda/rigveda.json', 'r', encoding='utf-8') as f:
    mantras_data = json.load(f)

# Create list of mantra titles for dropdown
mantra_names = [m['title'] for m in mantras_data]

# Dropdown to select a mantra
selected = st.selectbox("Choose a Mantra:", mantra_names)

# Find the selected mantra from the data
selected_mantra = None
for mantra in mantras_data:
    if mantra['title'] == selected:
        selected_mantra = mantra
        break

# Display the selected mantra details
if selected_mantra:
    st.header(f"📿 {selected_mantra['title']}")
    st.subheader(f"Reference: {selected_mantra['reference']}")
    
    # Audio player 
    st.markdown("### 🔊 Listen to the Mantra")
    audio_file_path = f"/home/sreeja/Documents/RigVeda/audio/{selected_mantra['title']}.mp3"
    
    try:
        audio_file = open(audio_file_path, 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3')
        audio_file.close()
    except FileNotFoundError:
        st.warning(f"Audio file not found: {selected_mantra['title']}.mp3")
    
    # Sanskrit text
    st.markdown("### Sanskrit")
    st.write(selected_mantra['sanskrit'])
    
    # Sanskrit syllables
    st.markdown("### Sanskrit Syllables")
    st.write(selected_mantra['sanskrit_syllables'])
    
    # Hindi translation
    st.markdown("### Hindi Translation")
    st.write(selected_mantra['hindi'])
    
    # English translation
    st.markdown("### English Translation")
    st.write(selected_mantra['english'])
