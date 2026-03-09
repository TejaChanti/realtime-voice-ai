import re

conversation = {
    "intent": None,
    "doctor": None,
    "date": None
}

# Supported doctors
DOCTORS = [
    "dentist",
    "cardiologist",
    "dermatologist",
    "neurologist",
    "orthopedic",
    "pediatrician",
    "gynecologist",
    "eye doctor",
    "ent",
    "general physician"
]

# Date keywords
DATES = {
    "today": "today",
    "tomorrow": "tomorrow",
    "day after tomorrow": "day after tomorrow"
}


def extract_doctor(text):
    for doctor in DOCTORS:
        if doctor in text:
            return doctor
    return None


def extract_date(text):
    for key in DATES:
        if key in text:
            return DATES[key]
    return None


def detect_intent(text):

    if any(word in text for word in ["book", "schedule", "appointment"]):
        return "book"

    if any(word in text for word in ["cancel", "delete"]):
        return "cancel"

    if any(word in text for word in ["reschedule", "move", "change"]):
        return "reschedule"

    return None


def process_intent(text):

    text = text.lower()

    intent = detect_intent(text)
    doctor = extract_doctor(text)
    date = extract_date(text)

    # update conversation memory
    if intent:
        conversation["intent"] = intent

    if doctor:
        conversation["doctor"] = doctor

    if date:
        conversation["date"] = date

    intent = conversation["intent"]
    doctor = conversation["doctor"]
    date = conversation["date"]

    # BOOK
    if intent == "book":

        if not doctor:
            return "Which doctor would you like to book?", "en"

        if not date:
            return f"When would you like to book the {doctor} appointment?", "en"

        return f"Your {doctor} appointment has been booked for {date}.", "en"

    # CANCEL
    if intent == "cancel":

        if not doctor:
            return "Which doctor's appointment do you want to cancel?", "en"

        cancelled_doctor = doctor
        conversation["doctor"] = None

        return f"Your {cancelled_doctor} appointment has been cancelled.", "en"

    # RESCHEDULE
    if intent == "reschedule":

        if not doctor:
            return "Which appointment do you want to reschedule?", "en"

        if not date:
            return "What date would you like to reschedule it to?", "en"

        return f"Your {doctor} appointment has been rescheduled for {date}.", "en"

    return "Sorry, I didn't understand. Can you repeat?", "en"