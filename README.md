# AgriIntel – AI-Powered Agricultural Decision Support Agent

AgriIntel is an agentic AI system that helps farmers make informed decisions
by combining **real-time weather data** with **soil health data** to recommend
best crops, irrigation timing, and actionable steps.




1) Install Docker

2) Run Ollama locally

3) Pull the phi:latest model before running your container

4) Only one Dockerfile → for your Streamlit + LangChain app

5) Only one docker-compose.yml → will run:

6) Your app

Connect to already running Ollama on host machine (no second Ollama container)
## 🚀 Features
- Real-time weather retrieval via OpenWeather API
- State-specific soil health dataset integration
- Dual-node agent:
  - **Weather Node** – parses live JSON weather data
  - **Soil Node** – fetches nutrient and pH details
- Supervisor agent merges both data sources using RAG (ChromaDB)
- Hyperlocal, actionable recommendations
- Built with **LangChain + Ollama + Streamlit**

---

## 📂 Project Structure



git clone https://github.com/Jurk06/Agritel-hackathon.git
cd Agritel-hackathon/Code


python -m venv .venv
source .venv/bin/activate      # On Linux/Mac
.venv\Scripts\activate         # On Windows

pip install --upgrade pip
pip install -r requirements.txt


streamlit run src/app.py
http://localhost:8501


docker run -p 8501:8501 your-docker-username/agriintel:latest