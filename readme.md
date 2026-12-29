#This project is for openapi langchain module lerning
# 1. Create virtual environment named '.venv'
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Install all dependencies from requirements.txt
pip install -r requirements.txt# openapi-lagnchain

#enable ui component for chat llm interaction
pip install fastapi uvicorn
#4. Run in ui for chat llm interaction
uvicorn server:app --reload