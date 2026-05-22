import os
import time
from flask import Flask, request, jsonify, render_template, redirect, url_for
from twilio.twiml.voice_response import VoiceResponse, Gather
from twilio.rest import Client
from dotenv import load_dotenv

from booking_system import BookingSystem
from knowledge_base import get_response
import course_booking

load_dotenv()

app = Flask(__name__)
booking_sys = BookingSystem()

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")
VOICE_WEBHOOK_URL = os.getenv("VOICE_WEBHOOK_URL", "http://localhost:5000/voice")
SIMULATE_MODE = os.getenv("SIMULATE_MODE", "true").lower() in ["true", "1", "yes"]

# In-memory store for call logs (for demo purposes)
call_logs = []

def add_log(caller, message, role="system"):
    log_entry = {
        "timestamp": time.time(),
        "caller": caller,
        "role": role,
        "message": message
    }
    call_logs.append(log_entry)
    print(f"[{role.upper()}] {caller}: {message}")

@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/dashboard')
def dashboard():
    return render_template('index.html')

@app.route('/logs')
def get_logs():
    return jsonify({"logs": call_logs})

@app.route('/trigger_call', methods=['POST'])
def trigger_call():
    data = request.json
    phone_number = data.get('phone_number')
    if not phone_number:
        return jsonify({"error": "Phone number is required"}), 400

    if SIMULATE_MODE:
        add_log(phone_number, "Starting SIMULATED call...", "system")
        # In a simulation, we just hit our own webhook manually or pretend it happened.
        # We will kick off a background thread or just return success
        add_log(phone_number, f"Simulated call placed to {phone_number}", "system")
        return jsonify({"status": "success", "message": "Simulated call started", "mode": "simulate"})
    else:
        try:
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            call = client.calls.create(
                to=phone_number,
                from_=TWILIO_FROM_NUMBER,
                url=VOICE_WEBHOOK_URL
            )
            add_log(phone_number, f"Real call placed. Call SID: {call.sid}", "system")
            return jsonify({"status": "success", "message": "Call initiated", "mode": "real", "call_sid": call.sid})
        except Exception as e:
            add_log(phone_number, f"Error placing call: {str(e)}", "error")
            return jsonify({"error": str(e)}), 500

@app.route('/voice', methods=['POST'])
def voice():
    caller = request.values.get('To', 'Unknown')
    add_log(caller, "Incoming webhook request to /voice", "system")
    
    response = VoiceResponse()
    gather = Gather(input='speech', action='/process', timeout=5, speechTimeout='auto')
    greeting = "Hello! Welcome to the AI Sales Simulator. Are you interested in our Python, Web Development, or AI courses?"
    gather.say(greeting)
    add_log(caller, greeting, "ai")
    
    response.append(gather)
    response.say("We didn't receive any input. Goodbye!")
    return str(response)

@app.route('/process', methods=['POST'])
def process():
    caller = request.values.get('To', 'Unknown')
    user_speech = request.values.get('SpeechResult', '')
    add_log(caller, user_speech, "user")
    
    response = VoiceResponse()
    
    if not user_speech:
        response.say("I didn't quite catch that. Goodbye!")
        return str(response)
    
    # Check if they want to book
    if 'book' in user_speech.lower():
        # Very simple extraction for demo
        course = "Unknown"
        for c in course_booking.get_available_courses():
            if c in user_speech.lower():
                course = course_booking.get_course_name(c)
                break
                
        booking_sys.save_booking(caller, course)
        msg = f"Great! I have booked you for the {course} course. We will send you an email shortly. Goodbye!"
        response.say(msg)
        add_log(caller, msg, "ai")
        return str(response)
        
    # Get answer from knowledge base
    ai_msg = get_response(user_speech)
    add_log(caller, ai_msg, "ai")
    
    gather = Gather(input='speech', action='/process', timeout=5)
    gather.say(ai_msg + " Would you like to book this course?")
    response.append(gather)
    response.say("Goodbye!")
    
    return str(response)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
