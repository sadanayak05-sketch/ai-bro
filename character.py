import random

CARTOON_NAMES = ["Bugs", "Daffy", "Snoopy", "Homer", "Mickey", "Bart", "Scooby", "Garfield", "Timmy the Toddler"]
STYLES = ["Classic 1930s Rubber Hose", "Modern Vector", "Anime Chibi", "Retro Pixel", "Claymation"]
CATCHPHRASES = [
    "What's up, buddy?",
    "Let's roll!",
    "Too fast for ya!",
    "Aww, nuts!",
    "Bazinga!",
    "Wanna play blocks with me?"
]
COLORS = ["Red", "Electric Blue", "Neon Green", "Sunny Yellow", "Purple", "Orange", "Pastel Pink"]
SUPERPOWERS = ["Invisibility", "Super Speed", "Talking to Animals", "Rubber Limbs", "Infinite Pockets", "Sugar Rush"]
VOICE_PROFILES = {
    "Timmy the Toddler": "High-pitched, enthusiastic child-like voice",
    "default": "Standard cartoon voice"
}

def generate_character():
    name = random.choice(CARTOON_NAMES)
    voice = VOICE_PROFILES.get(name, VOICE_PROFILES["default"])
    character = {
        "name": name,
        "style": random.choice(STYLES),
        "catchphrase": random.choice(CATCHPHRASES),
        "primary_color": random.choice(COLORS),
        "superpower": random.choice(SUPERPOWERS),
        "voice_profile": voice
    }
    return character

if __name__ == "__main__":
    char = generate_character()
    print("Generated Cartoon Character:")
    for k, v in char.items():
        print(f"  {k.capitalize()}: {v}")
