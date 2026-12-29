# SafeVerifyAI

A web app that checks news given as text, image or audio. It labels it **Genuine**, **Fake** or **Uncertain** and explains why.

## Built with
Python, Flask, HTML and the Google Gemini API (`gemini-3.5-flash-lite`)


## Limitation
It does not search live news, so it can be wrong, especially about recent events.
PROJECT DETAILS
Name: SafeVerifyAI
Type: Flask web app for AI-assisted news analysis
Input: text, image or audio
Output: Genuine, Fake or Uncertain, with an explanation
Tech: Python, Flask, Google Gemini API, HTML, CSS, python-dotenv
Author: Praneeth Varma (GitHub: praneethvarma270-wq)

HEADINGS AND WHAT TO EXPLAIN

📌 Overview
What the project is, the problem of fake news it addresses, and who can use it.

🚀 Key Features
Explain each one: text analysis, image analysis, audio analysis (transcribed first), result with explanation.

⚙️ How It Works
Numbered steps: user input → Flask receives it → audio is transcribed if needed → Gemini analyses it → result is shown.

🛠️ Technology Stack
A table listing each technology and what it is used for in this project.

💻 Installation and Setup
Explain each step in one line, with its command:
1. git clone https://github.com/praneethvarma270-wq/SafeVerifyAI.git
2. cd SafeVerifyAI
3. pip install -r requirements.txt
4. Create a .env file with GEMINI_API_KEY=your_api_key_here
5. python safeverify_backend_updated.py
6. Open http://127.0.0.1:5000

⚠️ Limitations
No live news search, answers can be wrong or outdated, accuracy not measured.

📈 Future Scope
Trusted news sources, automated tests, better error handling and upload checks.

👤 Author
Name and GitHub link.

RULES
Keep it neat and short. Use only the details given here and do not invent features or accuracy figures.

## Screenshots
<img width="887" height="1022" alt="Screenshot 2026-12-29 131238" src="https://github.com/user-attachments/assets/47645bd7-6d7d-48c7-98ea-e8c6f6d55044" />
