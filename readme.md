#This project is for openapi langchain module learning with multiple llm models and chat interaction with ui component.
# 1. Create virtual environment named '.venv'
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Install all dependencies from requirements.txt
pip install -r requirments.txt

# enable ui component for chat llm interaction
pip install fastapi uvicorn

# 4. Run in ui for chat llm interaction
uvicorn server:app --reload


# 5. Install ui for chat llm interaction streamlit
pip install streamlit