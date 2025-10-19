import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel

COMMAND_FILE_PATH = "assets/voice_command.wav"


class SpeechToText:
    def __init__(self, model: WhisperModel):
        self.model = model

    def get_text_from_audio(self):
        self.__record()
        return self.__transcribe_audio()

    def __record(self):
        duration = 5
        fs = 16000
        print("Recording...")
        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()
        write(COMMAND_FILE_PATH, fs, audio)

    def __transcribe_audio(self):
        print("Transcribing...")
        segments, _ = self.model.transcribe(COMMAND_FILE_PATH)
        return " ".join([s.text for s in segments])
