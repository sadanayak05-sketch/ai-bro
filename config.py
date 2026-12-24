import os

CONFIG = {
    "ASSISTANT_NAME": "AI Bro",
    "VERSION": "1.0.0",
    "PORT": int(os.environ.get("PORT", 8000)),
    "DEBUG": True,
    "LOG_LEVEL": "INFO"
}
