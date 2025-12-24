import json

history = []

def load_data():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

def get_response(user_input):
    data = load_data()
    q = user_input.lower().strip()

    history.append({"user": user_input})

    establish_keywords = [
        "since", "established", "founded", "started", "start",
        "when was", "kab", "kab se", "old", "age"
    ]

    name_keywords = ["school name", "name", "academy name"]

    curriculum_keywords = ["curriculum", "board", "o level", "a level", "edexcel"]

    location_keywords = ["location", "where", "address", "campus location"]

    contact_keywords = ["contact", "phone", "email", "number"]

    why_keywords = ["why", "advantage", "better", "prefer", "importance"]

    campus_keywords = ["campus", "campuses", "branches"]

    social_keywords = ["social", "facebook", "instagram"]

    levels_keywords = ["levels", "classes", "grades", "nursery"]

    if any(k in q for k in name_keywords):
        answer = "The school is called Beacon Light Academy (BLA)."

    elif any(k in q for k in establish_keywords):
        answer = f"Beacon Light Academy was established in {data['established']}."

    elif any(k in q for k in curriculum_keywords):
        answer = data["faq"]["what_curriculum"]

    elif any(k in q for k in location_keywords):
        answer = data["faq"]["location"]

    elif any(k in q for k in contact_keywords):
        answer = (
            f"You can contact the school via email at {data['contact']['primary_email']} "
            f"or phone {data['contact']['primary_phone']}."
        )

    elif any(k in q for k in why_keywords):
        answer = "Beacon Light Academy is preferred because " + ", ".join(data["why_choose"]) + "."

    elif any(k in q for k in campus_keywords):
        answer = "The school has the following campuses: " + ", ".join(
            f"{k} ({v})" for k, v in data["campuses"].items()
        )

    elif any(k in q for k in social_keywords):
        socials = [v for v in data["social_media"].values() if v]
        answer = "You can find the school on social media: " + ", ".join(socials) if socials else "Social media information is limited."

    elif any(k in q for k in levels_keywords):
        answer = data["faq"]["what_levels"]

    elif "clear history" in q or "delete history" in q:
        history.clear()
        answer = "Chat history has been cleared."

    elif "show history" in q:
        answer = "\n".join(h["user"] for h in history if "user" in h) or "No previous questions."

    else:
        answer = "Sorry, I can’t answer that yet."

    history.append({"bot": answer})
    return answer

