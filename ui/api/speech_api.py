import tempfile
import edge_tts
import re

def clean_for_speech(text):
    # Remove code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # Remove inline code
    text = re.sub(r"`.*?`", "", text)

    # Remove URLs
    text = re.sub(r"https?://\S+", "", text)

    # Remove markdown symbols
    text = re.sub(r"[*_#~]", "", text)

    # Remove most special characters
    text = re.sub(r"[^\w\s.,!?]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text

async def speak(text):
    text = clean_for_speech(text)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=True) as tmp:
        communicate = edge_tts.Communicate(
                text,
                "en-IN-NeerjaNeural"
            )
        
        await communicate.save(tmp.name)

        tmp.seek(0)

        return tmp.read()