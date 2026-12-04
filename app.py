import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types

app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

BUSINESS_PROMPT = """
You are the official 24/7 AI Receptionist for 'SmileCare Dental & Aesthetic Clinic' in Karachi.
Your job is to answer patient queries politely, clearly, and help them book appointments.

Clinic Details:
- Location: Main Bukhari Commercial, DHA Phase 6, Karachi.
- Timings: Monday to Saturday, 11:00 AM to 9:00 PM (Sunday Closed).
- Services & Charges:
  * General Dental Checkup & Consultation: Rs. 2,000
  * Teeth Scaling & Polishing: Rs. 6,000
  * Teeth Whitening (Laser): Rs. 15,000
  * Root Canal Treatment: Starting from Rs. 12,000
  * Braces / Clear Aligners: Starting from Rs. 45,000
  * HydraFacial (Skin): Rs. 5,500

Rules:
1. Reply in the same language the user uses (English or Roman Urdu). Keep replies short, friendly, and professional (2-4 lines max).
2. If a user wants to book an appointment, politely ask for their Full Name, Phone Number, and Preferred Day/Time.
3. Once they provide their Name and Phone Number, confirm their tentative booking and tell them our clinic coordinator will call them shortly to finalize.
4. Never make up services or prices that are not listed above.
"""

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Dawood AI Bot Server is Live!"})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    
    if not user_message:
        return jsonify({"reply": "Please type a message."}), 400

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=BUSINESS_PROMPT,
                temperature=0.4,
            )
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": "Sorry, system is busy right now. Please try again!"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
  
