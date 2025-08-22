from gtts import gTTS

# Teks yang mau diucapkan
teks = "Excuse me, I'm a bit lost. Could you help me find the National Museum?"

# Bahasa: 'id' untuk Indonesia, 'en' untuk Inggris
tts = gTTS(text=teks, lang='en')

# Simpan ke file audio
tts.save("could.mp3")

print("Selesai! File mama.mp3 sudah dibuat.")
