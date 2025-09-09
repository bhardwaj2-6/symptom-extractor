import json
import os

SYMPTOM_FILE = "symptom_dict.json"

def load_dict():
    if not os.path.exists(SYMPTOM_FILE):
        return {}
    with open(SYMPTOM_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_dict(symptom_dict):
    with open(SYMPTOM_FILE, "w", encoding="utf-8") as f:
        json.dump(symptom_dict, f, ensure_ascii=False, indent=2)

def add_symptom(symptom, synonyms):
    symptom_dict = load_dict()
    if symptom in symptom_dict:
        print(f"🔄 Updating existing symptom: {symptom}")
        symptom_dict[symptom] = list(set(symptom_dict[symptom] + synonyms))
    else:
        print(f"✅ Adding new symptom: {symptom}")
        symptom_dict[symptom] = synonyms
    save_dict(symptom_dict)

def remove_symptom(symptom):
    symptom_dict = load_dict()
    if symptom in symptom_dict:
        del symptom_dict[symptom]
        print(f"❌ Removed: {symptom}")
        save_dict(symptom_dict)
    else:
        print(f"⚠️ Symptom not found: {symptom}")

def list_symptoms():
    symptom_dict = load_dict()
    print("📋 Available Symptoms:")
    for s in sorted(symptom_dict.keys()):
        print("-", s)


# ----------------- Example Usage -----------------
if __name__ == "__main__":
    # Add new symptom
    add_symptom("nose bleeding", ["naak se khoon", "epistaxis", "naak khoon aana"])
    
    # Remove a symptom
    # remove_symptom("hallucination")
    
    # List all symptoms
    list_symptoms()
