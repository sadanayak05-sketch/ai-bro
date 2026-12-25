class EmotionallyAdaptiveEngine:
    def __init__(self):
        self.default_emotion = "neutral"

    def detect_emotion(self, text):
        text_lower = text.lower()
        if any(w in text_lower for w in ["happy", "joy", "excited", "awesome", "great", "fantastic"]):
            return "joyful"
        elif any(w in text_lower for w in ["sad", "frustrated", "error", "bug", "fail", "bad"]):
            return "empathetic"
        elif any(w in text_lower for w in ["urgent", "fast", "quick", "asap", "now"]):
            return "focused"
        else:
            return "calm"

    def adapt_response(self, text, base_response):
        emotion = self.detect_emotion(text)
        if emotion == "joyful":
            return f"[EMOTION: JOYFUL] That's fantastic energy, Operator! Let's amplify this momentum: {base_response}"
        elif emotion == "empathetic":
            return f"[EMOTION: EMPATHETIC] I understand this may be challenging. Let's recalibrate and resolve it together: {base_response}"
        elif emotion == "focused":
            return f"[EMOTION: FOCUSED] Priority override acknowledged. High-speed execution engaged: {base_response}"
        else:
            return f"[EMOTION: CALM] Equilibrium stable. {base_response}"
