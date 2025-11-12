import speech_recognition as sr

r = sr.Recognizer()
mic = sr.Microphone()

with mic as source:
    print("🎙 Adjusting for background noise…")
    r.adjust_for_ambient_noise(source)
    print("🎙 Say something...")
    audio = r.listen(source)

print("✅ Processing...")

try:
    text = r.recognize_google(audio)
    print("✅ You said:", text)
except Exception as e:
    print("❌ Error:", e)
