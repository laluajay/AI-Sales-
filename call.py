import os
import time
import requests
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")
VOICE_WEBHOOK_URL = os.getenv("VOICE_WEBHOOK_URL", "http://localhost:5000/voice")
SIMULATE_MODE = os.getenv("SIMULATE_MODE", "true").lower() in ["true", "1", "yes"]

def make_call(to_number):
    if SIMULATE_MODE:
        print(f"--- SIMULATION MODE ---")
        print(f"Simulating call to {to_number}")
        print("Sending request to /voice webhook...")
        
        try:
            # Trigger initial webhook
            resp = requests.post("http://localhost:5000/voice", data={"To": to_number})
            print("\n[AI RESPONSE from /voice]:\n", resp.text)
            
            # Simulate a user replying
            time.sleep(2)
            user_msg = "I want to hear about python."
            print(f"\n[USER SAYS]: {user_msg}")
            resp2 = requests.post("http://localhost:5000/process", data={"To": to_number, "SpeechResult": user_msg})
            print("\n[AI RESPONSE from /process]:\n", resp2.text)
            
            # Simulate user booking
            time.sleep(2)
            user_msg2 = "Yes I want to book it."
            print(f"\n[USER SAYS]: {user_msg2}")
            resp3 = requests.post("http://localhost:5000/process", data={"To": to_number, "SpeechResult": user_msg2})
            print("\n[AI RESPONSE from /process]:\n", resp3.text)
            
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to the local server. Make sure app.py is running on port 5000.")

    else:
        print(f"--- REAL MODE ---")
        if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
            print("Error: Twilio credentials are not set in .env")
            return
            
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        try:
            call = client.calls.create(
                to=to_number,
                from_=TWILIO_FROM_NUMBER,
                url=VOICE_WEBHOOK_URL
            )
            print(f"Call placed! SID: {call.sid}")
        except Exception as e:
            print(f"Error placing call: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        make_call(sys.argv[1])
    else:
        print("Usage: python call.py <phone_number>")
        print("Example: python call.py +1234567890")
