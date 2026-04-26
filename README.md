🤖 AI-Powered Talent Scouting & Engagement Agent
An AI agent that automates candidate discovery, engagement, and ranking based on a Job Description (JD).
________________________________________
🚀 Problem Statement
Recruiters spend significant time:
•	Filtering candidates manually
•	Evaluating skill fit
•	Checking candidate interest
This project solves that by:
✔ Parsing job descriptions
✔ Matching candidates intelligently
✔ Simulating recruiter outreach
✔ Ranking candidates based on Match Score and Interest Score
________________________________________
🧠 Features
•	🔍 JD Parsing using LLM
•	🧑‍💼 Candidate Matching with Explainability
•	💬 Simulated Conversational Outreach
•	📊 Dual Scoring System
•	🏆 Ranked Shortlist Output
________________________________________
🏗️ Architecture
Frontend (Streamlit)
↓
Backend (FastAPI)
↓
| JD Parser (LLM) |
| Candidate Matcher |
| Outreach Simulator (LLM) |
| Scoring Engine |
    ↓  
Database (JSON / SQLite)
________________________________________
⚙️ Tech Stack
•	Frontend: Streamlit
•	Backend: FastAPI
•	AI/LLM: OpenAI API
•	Database: JSON 
•	Language: Python
________________________________________
🧩 Workflow
1.	User inputs Job Description
2.	JD is parsed into structured fields:
o	Skills
o	Experience
o	Location
3.	Candidate dataset is scanned
4.	Each candidate is evaluated for:
o	Skill match
o	Experience fit
o	Location compatibility
5.	AI simulates recruiter-candidate interaction
6.	Interest Score is generated
7.	Final ranking is computed
________________________________________
🧮 Scoring Logic
✅ Match Score
Match Score =
(Skill Match × 0.5) +
(Experience Match × 0.3) +
(Location Match × 0.2)
💬 Interest Score
Candidate Response	Score
Actively looking	0.8 – 1.0
Open to opportunities	0.5 – 0.7
Not interested	0 – 0.3
🏆 Final Score
Final Score =
(Match Score × 0.7) +
(Interest Score × 0.3)
________________________________________
📊 Sample Input
Looking for a Python Developer with SQL and Machine Learning experience.
2–4 years experience. Remote role.
________________________________________
📈 Sample Output
[
{
"name": "Rahul",
"match_score": 0.85,
"interest_score": 0.9,
"final_score": 0.87,
"explanation": "Strong skill match and actively looking"
}
]
________________________________________
🖥️ Local Setup Instructions
1. Clone the Repository
git clone https://github.com/VAMSHIKADAVERGU/ai-talent-agent.git
cd ai-talent-agent
________________________________________
2. Create Virtual Environment
python -m venv venv
source venv/bin/activate (Mac/Linux)
venv\Scripts\activate (Windows)
________________________________________
3. Install Dependencies
pip install -r requirements.txt
________________________________________
4. Add Environment Variables
Create a .env file and add:
OPENAI_API_KEY=your_api_key_here
________________________________________
5. Run Backend
uvicorn main:app --reload
________________________________________
6. Run Frontend
streamlit run app.py
________________________________________
📂 Project Structure
├── app.py
├── main.py
├── jd_parser.py
├── matcher.py
├── scoring.py
├── outreach.py
├── data/
│ └── candidates.json
├── requirements.txt
└── README.md
________________________________________
🎥 Demo Video
(Add your video link here)
________________________________________
🌐 Live Demo
https://github.com/VAMSHIKADAVERGU/ai-talent-agent
________________________________________
👤 Author
GitHub: https://github.com/VAMSHIKADAVERGU
________________________________________
🎬 Demo Video Script (3–5 Minutes)
Intro:
Hi, this is my AI-Powered Talent Scouting & Engagement Agent. It helps recruiters automatically find, engage, and rank candidates based on job descriptions.
Step 1: Input JD
Enter a job description for a Python Developer with SQL and Machine Learning experience.
Step 2: Parsing & Matching
The system extracts skills and matches candidates using a scoring algorithm.
Step 3: Outreach Simulation
AI simulates recruiter interaction and generates candidate responses.
Step 4: Ranking Output
Candidates are ranked using Match Score and Interest Score.
Step 5: Architecture
Backend uses FastAPI, frontend uses Streamlit, and OpenAI powers the intelligence.
Closing:
This solution reduces recruiter effort and provides an actionable shortlist instantly.
________________________________________
📌 Future Improvements
•	Real-time LinkedIn/GitHub integration
•	Embeddings-based matching
•	Multi-turn conversations
•	Recruiter analytics dashboard
________________________________________

