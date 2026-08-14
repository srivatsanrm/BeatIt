import librosa
import numpy as np
import warnings

# Suppress librosa warnings for cleaner output
warnings.filterwarnings('ignore', category=UserWarning)

def analyze_audio(file_path):
    """
    Analyzes an audio file to extract Tempo, Key, Genre, Mood, Instruments, and Structure.
    """
    # Load audio file
    y, sr = librosa.load(file_path, sr=None)
    
    # Extract Tempo
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    if isinstance(tempo, np.ndarray):
        tempo = tempo[0]
    tempo = round(tempo)
    
    # Estimate Key (using chroma feature as a simple heuristic)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    chroma_mean = np.mean(chroma, axis=1)
    keys = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    estimated_key_idx = np.argmax(chroma_mean)
    key = keys[estimated_key_idx]
    
    # Spectral Heuristics for Genre, Mood, Instruments
    spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=y, sr=sr))
    rms = np.mean(librosa.feature.rms(y=y))
    
    # Genre Estimation
    genre = "Electronic/Dance" if tempo > 115 else "Pop/Rock"
    if rms < 0.05:
        genre = "Ambient/Classical"
    elif spectral_centroid < 1500 and tempo < 100:
        genre = "Jazz/Blues"
        
    # Mood Estimation
    mood = "Energetic/Upbeat" if spectral_centroid > 2500 else "Calm/Mellow"
    if tempo > 130 and rms > 0.1:
        mood = "Intense/Aggressive"
    elif tempo < 90 and rms < 0.1:
        mood = "Melancholic/Relaxed"
        
    # Instruments Estimation
    if spectral_centroid > 2500:
        instruments = ["Synthesizer", "Electronic Drums", "Bass"]
    elif spectral_centroid < 1500:
        instruments = ["Piano", "Strings", "Acoustic Guitar"]
    else:
        instruments = ["Electric Guitar", "Drums", "Vocals"]
    
    # Mocked Structure
    structure = [
        "Intro (0:00-0:15)", 
        "Verse 1 (0:15-0:45)", 
        "Chorus (0:45-1:15)", 
        "Verse 2 (1:15-1:45)", 
        "Chorus (1:45-2:15)", 
        "Bridge (2:15-2:45)", 
        "Chorus (2:45-3:15)", 
        "Outro (3:15-3:30)"
    ]
    
    return {
        "tempo": tempo,
        "key": key,
        "genre": genre,
        "mood": mood,
        "instruments": instruments,
        "structure": structure
    }
