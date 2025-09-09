import re
from rapidfuzz import fuzz

# ------------------------
# Symptom Dictionary (~50)
# ------------------------
import json

# Load dictionary
with open("symptom_dict.json", "r", encoding="utf-8") as f:
    SYMPTOM_DICT = json.load(f)

# Example usage
# print(SYMPTOM_DICT["fever"])  
# 👉 ["fever", "bukhar", "high temperature", "tez bukhar"]

# ------------------------
# Severity Dictionary
# ------------------------
SEVERITY_DICT = {
    "mild": ["mild", "thoda", "halki"],
    "moderate": ["moderate", "normal", "beech ki"],
    "severe": ["severe", "tez", "bahut zyada", "intense"]
}

# ------------------------
# Duration Patterns
# ------------------------
DURATION_PATTERNS = [
    r"\b(\d+)\s*(day|days|din)\b",
    r"\b(\d+)\s*(week|weeks|hafta|haftay)\b",
    r"\b(\d+)\s*(month|months|mahina|mahine)\b",
    r"\b(\d+)\s*(year|years|saal)\b",
    r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s*(day|week|month|year)\b"
]


BODY_LOCATION_DICT = {
    "head": ["head", "sir", "sar"],
    "chest": ["chest", "seena", "chati"],
    "stomach": ["stomach", "pet", "tummy", "abdomen"],
    "back": ["back", "pith", "kamar"],
    "leg": ["leg", "pair", "tang"],
    "arm": ["arm", "bahu", "hath"],
    "throat": ["throat", "gala"],
    "nose": ["nose", "naak"],
    "ear": ["ear", "kaan"],
    "eye": ["eye", "aankh"],
    "skin": ["skin", "chamdi"],
    "joint": ["joint", "guthna", "jod"]
}


# ------------------------
# Extraction Functions
# ------------------------
def extract_symptoms(text, symptom_dict, threshold=80):
    text = text.lower()
    detected = []
    for canonical, variants in symptom_dict.items():
        for variant in variants:
            if fuzz.partial_ratio(variant, text) >= threshold:
                detected.append(canonical)
                break
    return list(set(detected))

def extract_severity(text, severity_dict):
    text = text.lower()
    detected = []
    for level, variants in severity_dict.items():
        for v in variants:
            if v in text:
                detected.append(level)
                break
    return detected

def extract_duration(text, patterns):
    durations = []
    for pattern in patterns:
        matches = re.findall(pattern, text.lower())
        for match in matches:
            durations.append(" ".join(match))
    return durations


def extract_location(text, location_dict, threshold=85):
    text = text.lower()
    detected = []
    for canonical, variants in location_dict.items():
        for variant in variants:
            if fuzz.partial_ratio(variant, text) >= threshold:
                detected.append(canonical)
                break
    return list(set(detected))


# --- Auto-link symptoms with locations ---
def link_symptom_location(symptoms, locations):
    linked = []
    for s in symptoms:
        if s in ["pain", "ache", "dard", "headache", "abdominal pain", "chest pain", "back pain", "joint pain"]:
            for loc in locations:
                if loc in ["chest"] and s in ["pain", "ache", "dard"]:
                    linked.append("chest pain")
                elif loc in ["head"] and s in ["pain", "ache", "dard"]:
                    linked.append("headache")
                elif loc in ["stomach", "abdomen"] and s in ["pain", "ache", "dard"]:
                    linked.append("abdominal pain")
                elif loc in ["back"] and s in ["pain", "ache", "dard"]:
                    linked.append("back pain")
                elif loc in ["joint"] and s in ["pain", "ache", "dard"]:
                    linked.append("joint pain")
        else:
            linked.append(s)

    # remove duplicates
    return list(set(linked))


def extract_info(text):
    symptoms = extract_symptoms(text, SYMPTOM_DICT)
    severity = extract_severity(text, SEVERITY_DICT)
    duration = extract_duration(text, DURATION_PATTERNS)
    locations = extract_location(text, BODY_LOCATION_DICT)

    # auto-link step
    symptoms = link_symptom_location(symptoms, locations)

    return {
        "symptoms": symptoms,
        "severity": severity,
        "duration": duration,
        "locations": locations
    }

# ------------------------
# Example Usage
# ------------------------
if __name__ == "__main__":
    example1 = "Back me bahut tez dard hai."
    example2 = "I have a mild headache and chest pain for two weeks."
    example3 = "mujhe bukhar aur khansi hai, pet me dard bhi hai pichle 3 din se."
    example4 = "mujhe ulti aa rahi hai pichle 4din se aur mera sir dard kar raha hai."
    
    print(extract_info(example1))
    print(extract_info(example2))
    print(extract_info(example3))
    print(extract_info(example4))
    