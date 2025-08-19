from gtts import gTTS

# Teks yang mau diucapkan
teks = "So when they were old enough, she sent them out into the world to seek their fortunes."

# Bahasa: 'id' untuk Indonesia, 'en' untuk Inggris
tts = gTTS(text=teks, lang='en')

# Simpan ke file audio
tts.save("2.mp3")

print("Selesai! File mama.mp3 sudah dibuat.")
