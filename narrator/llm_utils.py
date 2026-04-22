import requests

def generate_description(objects):
    if not objects:
        return "I couldn't detect clear objects, but it looks like a general scene."

    prompt = f"""
    You are an AI scene narrator.

    Objects detected: {', '.join(objects)}

    Describe the scene naturally like a human.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()
        return data.get("response", "No response")

    except Exception as e:
        return f"Error connecting to AI: {str(e)}"