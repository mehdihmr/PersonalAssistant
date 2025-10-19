from piper import PiperVoice
import wave
import os
import winsound

FILENAME = "assets/llm_voice.wav"


class TextToSpeech:
    def __init__(self, piper_voice: PiperVoice):
        self.piper_voice = piper_voice

    def speak(self, text):
        try:
            with wave.open(FILENAME, "wb") as wav_file:
                self.piper_voice.synthesize_wav(text, wav_file)
            # wave_obj = sa.WaveObject.from_wave_file(FILENAME)
            # play_obj = wave_obj.play()
            # play_obj.wait_done()
            # Play the audio
            # wave_obj = sa.WaveObject.from_wave_file(FILENAME)
            # play_obj = wave_obj.play()
            # print("1")
            # # play_obj.wait_done()
            # while play_obj.is_playing():
            #     print(play_obj.is_playing())
            #     print(2)
            # return
            winsound.PlaySound(FILENAME, winsound.SND_FILENAME)
        except Exception as e:
            print(e)
        finally:
            # Clean up the temp file
            os.remove(FILENAME)
