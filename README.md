# AI Sales Call Simulator

A Flask application that acts as an AI-powered outbound sales call simulator. It integrates with Twilio for real voice calls and provides a "Simulation Mode" for local testing and demonstration.

## Features
- **Premium Web Dashboard:** A sleek, glassmorphism UI built with Vanilla CSS for monitoring and triggering calls.
- **Real & Simulated Calls:** Toggle between real Twilio calls and a local simulation using `.env`.
- **Live Call Transcripts:** Watch the AI and User converse in real-time on the dashboard.
- **Booking System:** Users can book "Python", "Web Development", or "AI" courses, which are saved to `student_bookings.json`.

## Setup Instructions

1. **Install Python Dependencies:**
   Make sure you have Python 3.8+ installed.
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Copy the example environment file and fill in your details.
   ```bash
   cp .env.example .env
   ```
   *Note: If `SIMULATE_MODE=true`, you don't need real Twilio credentials for local testing.*

3. **Run the Application:**
   ```bash
   python app.py
   ```

4. **Access the Dashboard:**
   Open [http://localhost:5000/dashboard](http://localhost:5000/dashboard) in your browser.

## Testing Locally

- To run unit tests:
  ```bash
  python -m unittest discover tests
  ```

- To simulate a conversation via CLI (optional):
  ```bash
  python call.py +1234567890
  ```

## Twilio Webhook Setup (For Real Calls)

If using real Twilio calls, you need to expose your local server to the internet using `ngrok`:
```bash
ngrok http 5000
```
Then update your `.env` file with the ngrok URL:
```
VOICE_WEBHOOK_URL=https://<your-ngrok-url>/voice
SIMULATE_MODE=false
```
