3D AI Model Generator (OpenSCAD Assistant)

    This project is an AI-powered chatbot capable of generating 3D models using OpenSCAD, as well as assisting with 3D printing-related issues.

Pipeline

Usuário digita no Streamlit
        ↓
streamlit_layout.py
        ↓
conversation_manager.py
        ↓
intent_router.py identifica assunto
        ↓
prompt_service.py monta prompt especialista
        ↓
openai_service.py chama OpenAI
        ↓
response_formatter.py formata bonito
        ↓
Streamlit exibe


Project structure

print3D-ia/
│
├── src/
│   │
│   ├── config/
│   │   ├── prompts.py
│   │   ├── settings.py
│   │
│   ├── core/                     # 🔥 NOVO (importante)
│   │   ├── intent_router.py     # detecta intenção do usuário
│   │   ├── prompt_builder.py
│   │
│   ├── services/
│   │   ├── conversation_manager.py
│   │   ├── openai_service.py
│   │
│   ├── util/
│   │   ├── helpers.py
│   │
│   ├── app.py
│   └── __init__.py
│
├── venv/
├── .env
├── .gitignore
├── README.md
├── requirements.txt