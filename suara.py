from gtts import gTTS

# Teks yang mau diucapkan
teks = "mama"

# Bahasa: 'id' untuk Indonesia, 'en' untuk Inggris
tts = gTTS(text=teks, lang='id')

# Simpan ke file audio
tts.save("mama.mp3")

print("Selesai! File mama.mp3 sudah dibuat.")
