
# SafeVerifyAI

A web app that checks news given as text, image or audio. It labels it **Genuine**, **Fake** or **Uncertain** and explains why.

## 📌 Overview

Fake news spreads quickly. SafeVerifyAI gives users an AI-based first check before they trust or share something.

## 🚀 Key Features

- **Text analysis:** checks a news statement or article
- **Image analysis:** checks news in an uploaded image
- **Audio analysis:** transcribes the audio, then checks it
- **Explanation:** shows the reason for the result

## ⚙️ How It Works

1. You enter or upload the news.
2. Flask receives it.
3. Audio is transcribed, if needed.
4. Gemini analyses it.
5. The result is shown.

## 🛠️ Technology Stack

| Technology | Used for |
|---|---|
| Python, Flask | Backend |
| Google Gemini API (`gemini-3.5-flash-lite`) | Analysis |
| HTML, CSS | Web page |
| python-dotenv | Loading the API key |

## 💻 Installation and Setup

```bash
git clone https://github.com/praneethvarma270-wq/SafeVerifyAI.git
cd SafeVerifyAI
pip install -r requirements.txt
```

Create a `.env` file containing `GEMINI_API_KEY=your_api_key_here`, then run:

```bash
python safeverify_backend_updated.py
```

Open http://127.0.0.1:5000 in your browser.

## ⚠️ Limitations

It does not search live news, so it can be wrong or outdated. Accuracy has not been measured.

## 📈 Future Scope

Trusted news sources, automated tests and better error handling.

## 👤 Author

**Praneeth Varma** · [GitHub](https://github.com/praneethvarma270-wq)

## Screenshots
<img width="1073" height="1007" alt="Screenshot 2026-12-29 130540" src="https://github.com/user-attachments/assets/6749b630-d98e-466a-a37f-724ff56700fd" />
<img width="1055" height="961" alt="Screenshot 2026-12-29 130613" src="https://github.com/user-attachments/assets/155dbddc-ced8-4793-9b65-1247772b7505" />
<img width="1055" height="1007" alt="Screenshot 2026-12-29 130641" src="https://github.com/user-attachments/assets/74d7d519-ef6f-4f59-9264-5ab1b3eebc44" />
<img width="1062" height="897" alt="Screenshot 2026-12-29 130726" src="https://github.com/user-attachments/assets/03166cb1-2d93-431c-9d58-c2fe2ea8641a" />
<img width="1070" height="998" alt="Screenshot 2026-12-29 130755" src="https://github.com/user-attachments/assets/b27090f1-ee62-4bf5-83f4-596b4a05c03f" />
<img width="1083" height="952" alt="Screenshot 2026-12-29 130822" src="https://github.com/user-attachments/assets/99a1faa4-0fba-4d4a-bf41-7273c437d878" />
<img width="956" height="1026" alt="Screenshot 2026-12-29 130857" src="https://github.com/user-attachments/assets/299d6032-e42f-4ea0-9e7f-05cfa08a115e" />
<img width="807" height="1021" alt="Screenshot 2026-12-29 130930" src="https://github.com/user-attachments/assets/e61be468-6b77-455f-8721-1fc3c4d0dfca" />
<img width="886" height="1027" alt="Screenshot 2026-12-29 131031" src="https://github.com/user-attachments/assets/3aac61fc-6346-49e6-84b8-ff7f243d5f2b" />
<img width="880" height="1026" alt="Screenshot 2026-12-29 131154" src="https://github.com/user-attachments/assets/599d4376-69d5-44d3-981e-90e317122f06" />
<img width="887" height="1022" alt="Screenshot 2026-12-29 131238" src="https://github.com/user-attachments/assets/9a76e1ae-677a-4667-9dcf-d46b6a2d9e72" />
<img width="892" height="1012" alt="Screenshot 2026-12-29 190059" src="https://github.com/user-attachments/assets/701cf039-ec44-4ef2-a628-71790eea9c17" />









