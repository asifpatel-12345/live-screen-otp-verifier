# 🔐 Live Screen OTP Verification System

A dark-themed, animated **OTP Verification Web Application** built with **Python (Flask)** on the backend and **HTML5, CSS3, JavaScript (Web Audio API)** on the frontend. It generates live 4-digit OTPs, displays an on-screen OTP banner with a 30-second countdown timer, plays custom synthesized sound effects, and delivers animated **Access Granted** and **Access Denied / Expired** feedback states.

---

## ✨ Key Features

* **Live Screen OTP Banner:** Displays the backend-generated 4-digit OTP right on the screen with **Fill** (auto-fill) and **New** (regenerate) controls.
* **30-Second Countdown Timer & Progress Bar:** Tracks remaining OTP validity in real time, switches to a red alert state in the final seconds, and auto-expires when time runs out.
* **Animated Verification States:**
  * **Access Granted:** Green glowing card, pop-in animation, and check badge on valid OTP.
  * **Access Denied:** Red glowing card with horizontal shake animation on invalid OTP.
  * **OTP Expired:** Automatic expiry alert followed by fresh OTP generation.
* **Built-In Sound Effects:** Uses the browser's Web Audio API for key presses, button clicks, success chimes, error buzzes, and expiry tones—plus a **Sound: ON/OFF** toggle.
* **Keyboard-Friendly OTP Inputs:** Automatic focus advance on digit entry, `Backspace` navigation, and `Enter` key submission.

---

## 📁 Project Structure

```text
otp_screen_app/
├── app.py
├── README.md
└── templates/
    └── index.html