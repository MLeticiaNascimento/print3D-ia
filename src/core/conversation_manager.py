from src.core.intent_user import detect_intent
from src.services.prompt_service import get_system_prompt, get_confirmation_prompt
from src.services.ai_service import AIService
from src.services.translator_service import translate


class ConversationManager:

    def __init__(self):
        self.llm = AIService()
        self.state = {
        "waiting_confirmation": False,
        "last_intent": None,
        "last_user_input": None,
        "user_language": None
        }


    def get_response(self,user_text):

        translated_text = translate(user_text)

        lines = translated_text.split("\n")
        original_language = lines[0].replace("Language: ", "").strip()
        translated_text = lines[1].replace("Translation: ", "").strip()
        
        self.state["user_language"] = original_language

    #Waiting for user confirmation
        if self.state["waiting_confirmation"]:
            if self.llm.is_confirmation(translated_text):
                self.state["waiting_confirmation"] = False
                system_prompt = get_system_prompt(self.state["last_intent"])

                messages = [
                    {
                        "role": "system", 
                        "content": system_prompt + f"\nRespond in {original_language}."
                    },
                    {
                        "role": "user", 
                        "content": self.state["last_user_input"]
                    }
                ]
                return self.llm.get_ai_response(messages)
            
            else:
                return self.generate_confirmation(translated_text, original_language)

        #Interation 1 detect intent
        intent = detect_intent(translated_text)

        self.state["last_intent"] = intent
        self.state["last_user_input"] = translated_text
        self.state["waiting_confirmation"] = True

        return self.generate_confirmation(translated_text, original_language)
        
    
    
    def generate_confirmation(self,user_text, language):

        system_prompt = get_confirmation_prompt()
        system_prompt = system_prompt + f"nAlways respond in {language}."

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text}
        ]
        return self.llm.get_ai_response(messages)
    

    def generate_solution(self):

        intent = self.state["last_intent"]
        user_text = self.state["last_user_input"]
        language = self.state["user_language"]

        system_prompt = get_system_prompt(intent)
        system_prompt = system_prompt + f"nAlways respond in {language}."

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text}
        ]

        return self.llm.get_ai_response(messages)
    