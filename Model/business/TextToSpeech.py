"""-----------------------------------------------------------------------------------------------------------------------------------
TextToSpeech.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from gtts import gTTS
import pygame


class TextToSpeech:
    def __init__(self, language, isSlow):
        self.language = language
        self.isSlow = isSlow

    def play(self, text):
        speech = gTTS(text, lang=self.language, slow=self.isSlow)
        speech.save("instruction.mp3")

        pygame.mixer.init()
        pygame.mixer.music.load("instruction.mp3")
        pygame.mixer.music.play()

    def reset(self):
        pygame.mixer.music.stop()
        pygame.mixer.quit()
