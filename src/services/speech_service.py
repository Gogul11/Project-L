import tempfile
from faster_whisper import WhisperModel

model = WhisperModel("base")

async def speech_to_text(audio_bytes : bytes):
    with tempfile.NamedTemporaryFile(prefix=".wav", delete=False) as temp:
        temp.write(audio_bytes)
        temp_path = temp.name
    
    segments, _ = model.transcribe(temp_path)
    print(segments)
    text = " ".join([s.text for s in segments])

    return text