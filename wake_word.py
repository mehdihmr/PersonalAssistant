from pvporcupine import Porcupine
import struct
import sounddevice as sd
from sounddevice import InputStream


class WakeWord:
    def __init__(self, porcupine: Porcupine):
        self.porcupine = porcupine
        self.stream: InputStream = None

    def get_wake_word(self):
        self.stream = sd.InputStream(channels=1, samplerate=16000, dtype="int16")
        self.stream.start()
        while True:
            keyword_index = self.__detect_wake_word()
            if keyword_index >= 0:
                print("Keyword detected")
                break

    def __detect_wake_word(self) -> int:
        try:
            pcm_bytes, overflowed = self.stream.read(self.porcupine.frame_length)
            if overflowed:

                return -1

            pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm_bytes)

            keyword_index = self.porcupine.process(pcm)
            return keyword_index

        except Exception:
            return -1
