from src.core.intent_user import detect_intent
from src.services.prompt_service import get_system_prompt
from src.services.ai_service import AIService
from src.services.translator_service import translate

class ConversationManager:

    def __init__(self):
        self.llm = AIService()


    def get_response(self,user_text):

        translated_text = translate(user_text)

        lines = translated_text.split("\n")
        original_language = lines[0].replace("Language: ", "").strip()
        translated_text = lines[1].replace("Translation: ", "").strip()

        intent = detect_intent(translated_text)
        system_prompt = get_system_prompt(intent)

        final_system_prompt = f"""
        You must respond to the user in {original_language}.
        """

        messages = [
            {"role": "system", "content": final_system_prompt},
            {"role": "user", "content": translated_text}
        ]
        
        ai_response = self.llm.get_ai_response(messages)
        
        return ai_response
    