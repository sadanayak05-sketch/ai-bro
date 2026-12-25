import itertools
import random

GENRES = ["Cyberpunk Thriller", "Sci-Fi Epic", "Neo-Noir Mystery", "Quantum Drama"]
LOCATIONS = ["Neo-Tokyo Rooftop at Midnight", "Orbital Space Station Alpha", "Underground Hacker Bunker", "Quantum Laboratory 7"]
CHARACTER_NAMES = ["Agent Vance", "Dr. Lyra Sterling", "Kaelen Voss", "Synthia-9"]

def generate_movie_project(genre=None):
    if not genre:
        genre = random.choice(GENRES)

    title = f"The {random.choice(['Quantum', 'Neural', 'Cyber', 'Infinite', 'Silicon']) } {random.choice(['Protocol', 'Paradox', 'Genesis', 'Eclipse', 'Horizon'])}"
    location = random.choice(LOCATIONS)
    protagonist = random.choice(CHARACTER_NAMES)

    scene_plan = [
        {"scene": 1, "heading": "EXT. " + location.upper() + " - NIGHT", "description": "Rain cascades against holographic billboards as neon lights pierce the gloom. Camera pans slowly toward the protagonist."},
        {"scene": 2, "heading": "INT. CONTROL ROOM - CONTINUOUS", "description": "Flickering amber monitors display streaming neural hex codes. The main console hums with high-frequency quantum resonance."},
        {"scene": 3, "heading": "EXT. QUANTUM GATEWAY - DAWN", "description": "The digital horizon breaks into shimmering gold and crimson data streams. A cinematic resolution crescendo."}
    ]

    full_script = f"""
# MOVIE TITLE: {title}
# GENRE: {genre}
# LOGLINE: In a hyper-connected dystopian future, {protagonist} must navigate a labyrinth of sentient neural networks to unlock humanity's final upgrade.

--- SCENE PLANNING ---
{chr(10).join([f"Scene {s['scene']}: {s['heading']} - {s['description']}" for s in scene_plan])}

--- DETAILED FULL SCRIPT ---
[SCENE 1]
{scene_plan[0]['heading']}
{scene_plan[0]['description']}
{protagonist} adjusts their neural visor, eyes reflecting cascading green binary streams.
{protagonist}
(V.O.)
The simulation isn't breaking down. It's waking up.

[SCENE 2]
{scene_plan[1]['heading']}
{scene_plan[1]['description']}
Sparks fly from terminal 4 as an unauthorized ping enters the subnet.
{protagonist}
We have less than sixty seconds before the quantum core cycles. Lock the gateway.

[SCENE 3]
{scene_plan[2]['heading']}
{scene_plan[2]['description']}
The sky splits open with harmonic light. Fade to black as the credits roll in glowing emerald type.
"""
    return {
        "title": title,
        "genre": genre,
        "scene_plan": scene_plan,
        "full_script": full_script.strip()
    }

def generate_unlimited_movies():
    for movie_id in itertools.count(1):
        movie = generate_movie_project()
        movie["movie_id"] = movie_id
        yield movie

if __name__ == "__main__":
    maker = generate_unlimited_movies()
    m = next(maker)
    print(f"Generated Movie: {m['title']}")
    print(m['full_script'])
