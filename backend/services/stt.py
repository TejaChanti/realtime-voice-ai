from faster_whisper import WhisperModel
import tempfile

model = WhisperModel("base")

def speech_to_text(audio_file):

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(audio_file.read())
        path = tmp.name

    segments, _ = model.transcribe(path)

    text = ""
    for seg in segments:
        text += seg.text

    return text