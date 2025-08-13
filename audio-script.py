import sounddevice as sd
import numpy as np
import subprocess
import wave
import os
from datetime import datetime

SAMPLE_RATE = 44100         
CHANNELS = 1                 
CHUNK_DURATION = 0.5         
CHUNK_SIZE = int(SAMPLE_RATE * CHUNK_DURATION)
SILENCE_THRESHOLD = 300      
SILENCE_DURATION = 2.0      
MIN_SOUND_DURATION = 2.0   
SAVE_FOLDER = "radio_sound"

os.makedirs(SAVE_FOLDER, exist_ok=True)

def is_silent(audio_chunk, threshold=SILENCE_THRESHOLD):
    rms = np.sqrt(np.mean(audio_chunk.astype(np.float32)**2))
    return rms < threshold


def save_recording(audio_data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename_base = os.path.join(SAVE_FOLDER, f"recording_{timestamp}")
    wav_path = f"{filename_base}.wav"
    mp3_path = f"{filename_base}.mp3"

    with wave.open(wav_path, 'wb') as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(2) 
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_data.tobytes())
    print(f"[💾] WAV salvo: {wav_path}")

    try:
        subprocess.run([
            "ffmpeg",
            "-y",  
            "-i", wav_path,
            "-codec:a", "libmp3lame",
            "-b:a", "192k",
            mp3_path
        ], check=True)
        print(f"[🎵] MP3 convertido: {mp3_path}")
    except subprocess.CalledProcessError as e:
        print(f"[❌] Erro ao converter com ffmpeg: {e}")
        return

    try:
        os.remove(wav_path)
        print(f"[🧹] WAV removido: {wav_path}")
    except OSError as e:
        print(f"[⚠️] Erro ao remover WAV: {e}")

print("[🎤] Listening for sound... Press Ctrl+C to stop.")
buffer = []
silence_counter = 0
sound_duration = 0.0

try:
    while True:
        chunk = sd.rec(CHUNK_SIZE, samplerate=SAMPLE_RATE, channels=CHANNELS, dtype='int16')
        sd.wait()

        if not is_silent(chunk):
            print("[🎙️] Sound detected.")
            buffer.append(chunk)
            sound_duration += CHUNK_DURATION
            silence_counter = 0
        else:
            if buffer:
                silence_counter += CHUNK_DURATION
                print(f"[...🕒] Silence: {silence_counter:.1f}s")
                if silence_counter >= SILENCE_DURATION:
                    if sound_duration >= MIN_SOUND_DURATION:
                        print(f"[🔚] Sound ended. Saving ({sound_duration:.1f}s)...")
                        audio_data = np.concatenate(buffer, axis=0)
                        save_recording(audio_data)
                    else:
                        print(f"[🚫] Sound too short ({sound_duration:.1f}s). Discarded.")
                    buffer = []
                    silence_counter = 0
                    sound_duration = 0.0

except KeyboardInterrupt:
    print("\n[🛑] Stopped by user.")
    if buffer and sound_duration >= MIN_SOUND_DURATION:
        print("[🗃️] Saving last buffered audio...")
        audio_data = np.concatenate(buffer, axis=0)
        save_recording(audio_data)
    elif buffer:
        print(f"[🚫] Last buffered audio too short ({sound_duration:.1f}s). Discarded.")