import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5  # sekundy nagrania
sample_rate = 44100

print("Mów teraz...")
recording = sd.rec(
  int(duration * sample_rate), # liczba próbek do nagrania
  samplerate=sample_rate,      # częstotliwość próbek
  channels=1,                  # 1 znaczy mono nagranie
  dtype="int16")               # typ danych dla nagranych próbek
sd.wait()  # czekanie na zakończenie nagrywania

wav.write("output.wav", sample_rate, recording)
print("Nagrywanie zakończone, trwa rozpoznawanie...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="pl-PL")
    print("Powiedziałeś:", text)
    lang = input("""Na jaki język chcesz przetłumaczyć tekst?

Język        Kod
Angielski    en
Hiszpański   es
Rosyjski     ru
Portugalski  pt
Indonezyjski id
Polski       pl
Włoski       it
Turecki      tr

Wpisz kod języka:""")
except sr.UnknownValueError:             # - jeśli Google nie mogło zrozumieć mowy z powodu hałasu lub ciszy
    print("Mowa nie została rozpoznana.")
except sr.RequestError as e:             # - jeśli nie ma połączenia z Internetem lub API jest niedostępne
    print(f"Błąd usługi: {e}")

translator = Translator()
translated = translator.translate(text, dest=lang)  # 'en' w argumencie oznacza język angielski
print("🌍 Tłumaczenie na angielski:", translated.text)























































