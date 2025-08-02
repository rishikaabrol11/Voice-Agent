import speech_recognition as sr
import requests

WEBHOOK_URL = 'https://rishikaabrol2.app.n8n.cloud/webhook-test/vapi-webhook'  # Replace with your actual webhook URL

r = sr.Recognizer()

print("🎤 Speak your command...")

with sr.Microphone() as source:
    audio = r.listen(source)

try:
    # Convert voice to text
    text = r.recognize_google(audio)
    print("You said:", text)

    # Send to webhook
    response = requests.post(WEBHOOK_URL, json={"message": text})
    print("✅ Sent to n8n. Status Code:", response.status_code)

except sr.UnknownValueError:
    print("❌ Could not understand audio.")
except sr.RequestError as e:
    print("❌ Could not request results; {0}".format(e))
