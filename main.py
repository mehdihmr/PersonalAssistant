from wake_word import WakeWord
from stt import SpeechToText
import pvporcupine
from faster_whisper import WhisperModel
from llm import query_ollama
from piper import PiperVoice

from tts import TextToSpeech
import random
import os

CHOICES = [
    "Yes, how can I help you",
    "Hi there, how may I assist you today",
    "I am waiting for you orders, sir",
    "I am ready, as me anything",
    "Yes, sir. Waiting for your commands",
]

POINTS = [",", ".", ":", ";", "!", "?", "\n", "\t"]
ACCESS_KEY = os.getenv("PORCUPINE_ACCESS_KEY")

porcupine = pvporcupine.create(keyword_paths=["assets/Hey_Candy.ppn"], access_key=ACCESS_KEY)
wake_word = WakeWord(porcupine)

model = WhisperModel("tiny")
stt = SpeechToText(model)

piper_voice = PiperVoice.load("assets/en_US-lessac-medium.onnx")
tts = TextToSpeech(piper_voice)


print("Personal assistant starting")

while True:
    wake_word.get_wake_word()

    choice_index = random.randint(0, 4)
    tts.speak(CHOICES[choice_index])

    voice_command_text: str = stt.get_text_from_audio()
    print(f"You said: {voice_command_text}")

    if voice_command_text.strip().lower() == "exit":
        tts.speak("See you soon!")
        break

    buffer = ""
    for chunk in query_ollama(voice_command_text):
        buffer += chunk
        if chunk in POINTS:
            tts.speak(buffer)
            buffer = ""
    if buffer:
        tts.speak(buffer)
