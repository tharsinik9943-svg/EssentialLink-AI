from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Demo knowledge only. Replace with reviewed, current official service information
# before using this project with real users.
JOURNEYS = {
    "student": {
        "title": "Student education support",
        "summary": "A starting guide for families supporting a student entering college.",
        "steps": [
            {"title": "Identify the support needed", "detail": "Clarify whether you need scholarship information, fee support, hostel support, or another service."},
            {"title": "Check official eligibility", "detail": "Use the relevant official scheme website or authorized office to verify current eligibility and deadlines."},
            {"title": "Prepare documents", "detail": "Ask the official service provider for its current document checklist. Requirements can differ by scheme."},
            {"title": "Submit through the official channel", "detail": "Apply only through the official portal or authorized service centre."},
            {"title": "Track the application", "detail": "Keep the acknowledgement number and check status through the official channel."}
        ]
    },
    "farmer": {
        "title": "Farmer service support",
        "summary": "A starting guide to finding the right agricultural support channel.",
        "steps": [
            {"title": "Describe the requirement", "detail": "Identify whether the need relates to crop advice, input support, insurance, irrigation, or another service."},
            {"title": "Find the responsible official channel", "detail": "Contact the local agriculture department or an authorized service centre to confirm the correct scheme."},
            {"title": "Verify eligibility and documents", "detail": "Confirm current rules, required records, and deadlines with an official source."},
            {"title": "Submit or request assistance", "detail": "Use the official channel and retain any receipt or acknowledgement."},
            {"title": "Check progress", "detail": "Follow up using the official reference number or local department contact."}
        ]
    },
    "senior": {
        "title": "Senior citizen service support",
        "summary": "A starting guide for navigating a service with accessible, human-assisted support.",
        "steps": [
            {"title": "Identify the service", "detail": "Clarify whether the need concerns a pension, healthcare access, identity document, or another service."},
            {"title": "Ask an authorized support point", "detail": "A government office or authorized service centre can confirm the correct process."},
            {"title": "Confirm documents and eligibility", "detail": "Check current requirements directly with the responsible department."},
            {"title": "Complete the official process", "detail": "Use the official portal or ask a trusted authorized helper to assist."},
            {"title": "Keep proof and follow up", "detail": "Store the acknowledgement safely and verify progress through the official channel."}
        ]
    }
}

def detect_journey(text):
    value = (text or "").lower()
    if any(word in value for word in ["student", "college", "scholarship", "education", "daughter", "son"]):
        return "student"
    if any(word in value for word in ["farmer", "farm", "crop", "agriculture", "irrigation"]):
        return "farmer"
    if any(word in value for word in ["senior", "elder", "pension", "old age"]):
        return "senior"
    return None

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/guide")
def guide():
    data = request.get_json(silent=True) or {}
    situation = data.get("situation", "").strip()
    language = data.get("language", "English")
    key = detect_journey(situation)
    if not key:
        return jsonify({
            "matched": False,
            "message": "I could not confidently identify a service journey from that description. Please add a few details, such as student, farmer, pension, or the service you need."
        }), 200

    journey = JOURNEYS[key]
    return jsonify({
        "matched": True,
        "journey_key": key,
        "title": journey["title"],
        "summary": journey["summary"],
        "language": language,
        "steps": journey["steps"],
        "notice": "Prototype guidance only. Verify eligibility, documents, deadlines and application status with the relevant official source."
    })

if __name__ == "__main__":
    app.run(debug=True)
