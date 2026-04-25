from src.services.ai_service import AIService

translator_ai = AIService()

def translate(user_text):

    messages = [
        {
            "role": "system",
            "content": """
            You are a professional translator.

            Your only task:
            1. Identify the original language of the user.
            2. Translate the user's text to English.

            Returne ONLY in this exact format:

            Language: <detected language>
            Translation: <english translation>

            Do not explain anything.
           
            """
            },
            {
                "role": "user",
                "content": user_text
        }
    ]

    translated_text = translator_ai.get_ai_response(messages)
    return translated_text.strip()