# 3D Printing AI Assistant

An intelligent assistant designed to support 3D printing users with troubleshooting and 3D model generation.

This project applies artificial intelligence to help diagnose common 3D printing issues and generate printable 3D models using OpenSCAD code.

---

## Features

- 3D printer troubleshooting assistant  
- AI-based diagnosis of printing issues such as bed adhesion, nozzle clogging, temperature and filament problems  
- 3D model generation using OpenSCAD  
- Multilingual support with automatic translation before processing  
- Conversational interface for user interaction  
- Web interface built with Streamlit  

---

## Technologies Used

- Python  
- Streamlit  
- Google Gemini API  
- OpenSCAD (for parametric 3D modeling logic)  
- Custom intent classification system  

---

## System Overview

1. The user submits a message in any language  
2. The system identifies the user intent:
   - Maintenance (printer issues)
   - Model creation
   - General assistance  
3. The message is translated to English when necessary  
4. The AI processes the request using the Gemini model  
5. The response is returned in the user’s original language  

---

## How to Run Locally

```bash
# Clone the repository
git clone https://github.com/your-username/print3D-ia.git

# Navigate to the project folder
cd print3D-ia

# Create a virtual environment
python -m venv venv

# Activate the environment
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the Streamlit application
streamlit run app.py