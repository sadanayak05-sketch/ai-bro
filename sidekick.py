import random

SIDEKICK_TYPES = ["Robot Sidekick", "Talking Animal", "Mini Clone", "Floaty Spirit", "Hoverboard Companion"]
PERSONALITIES = ["Sarcastic", "Hyperactive", "Overly Cautious", "Loyal and Brave", "Sleepy"]

def generate_sidekick():
    sidekick = {
        "type": random.choice(SIDEKICK_TYPES),
        "personality": random.choice(PERSONALITIES),
        "gadget": random.choice(["Laser pointer", "Jetpack", "Shield generator", "Snack dispenser", "Holoscreen"]),
        "loyalty_rating": f"{random.randint(85, 100)}%"
    }
    return sidekick

if __name__ == "__main__":
    sk = generate_sidekick()
    print("Generated Sidekick Character:")
    for k, v in sk.items():
        print(f"  {k.capitalize()}: {v}")
