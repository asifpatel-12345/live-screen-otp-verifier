import random
import time
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

OTP_VALIDITY_SECONDS = 30
current_otp = None
otp_expires_at = 0


def generate_fresh_otp():
    global current_otp, otp_expires_at
    current_otp = str(random.randint(1000, 9999))
    otp_expires_at = time.time() + OTP_VALIDITY_SECONDS
    return current_otp, OTP_VALIDITY_SECONDS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get-otp", methods=["GET"])
def get_otp():
    otp, ttl = generate_fresh_otp()
    return jsonify({
        "otp": otp,
        "expires_in": ttl
    })


@app.route("/verify", methods=["POST"])
def verify():
    data = request.get_json() or {}
    user_otp = str(data.get("otp", "")).strip()

    if not current_otp or time.time() > otp_expires_at:
        return jsonify({
            "status": "expired",
            "title": "OTP Expired",
            "message": "Time is up! Generating a fresh OTP for you."
        })

    if user_otp == current_otp:
        return jsonify({
            "status": "success",
            "title": "Access Granted",
            "message": "OTP verified successfully. Vault unlocked!"
        })

    return jsonify({
        "status": "error",
        "title": "Access Denied",
        "message": "Wrong OTP entered. Check the active OTP on screen and try again."
    })


if __name__ == "__main__":
    app.run(debug=True)