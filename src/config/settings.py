import os 
from dotenv import load_dotenv

load_dotenv()
gemini_key = os.getenv("gemini_key")
model_name = "models/gemini-2.5-flash"
frequency_penalty= 0.3
temperature = 0.3
max_tokens= 300