import google.generativeai as genai
from src.config.settings import gemini_key, model_name, temperature,max_tokens

genai.configure(api_key=gemini_key)

class AIService:

    def get_ai_response(self, messages):

        model = genai.GenerativeModel(model_name)

        full_prompt =  ""

        for msg in messages:
            if msg["role"] =="system":
                full_prompt += f"System instruction: \n {msg['content']}\n\n"
            elif msg["role"] == "user":
                full_prompt += f"User message: \n{msg['content']}\n\n"      
        
        response = model.generate_content(full_prompt)
        return response.text

        

    def is_confirmation(self, text):
        confirmation = ["yes", "yeah", "yup", "indeed", "correct"]
        return any(word in text.lower() for word in confirmation)