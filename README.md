# SafeVerifyAI

A web app that checks news given as text, image or audio. It labels it **Genuine**, **Fake** or **Uncertain** and explains why.

## Built with
Python, Flask, HTML and the Google Gemini API (`gemini-3.5-flash-lite`)

## How to run
1. `pip install -r requirements.txt`
2. Set your `GEMINI_API_KEY`
3. `python safeverify_backend_updated.py`
4. Open http://localhost:5000

## Limitation
It does not search live news, so it can be wrong, especially about recent events.

## Screenshots
![Result 1](Screenshot%202026-12-29%20130540.png)
![Result 2](Screenshot%202026-12-29%20130613.png)
![Result 3](Screenshot%202026-12-29%20130641.png)
![Result 4](Screenshot%202026-12-29%20130726.png)
![Result 5](Screenshot%202026-12-29%20130755.png)
![Result 6](Screenshot%202026-12-29%20130822.png)
![Result 7](Screenshot%202026-12-29%20130857.png)
![Result 8](Screenshot%202026-12-29%20130930.png)
![Result 9](Screenshot%202026-12-29%20131031.png)
![Result 10](Screenshot%202026-12-29%20131154.png)
![Result 11](Screenshot%202026-12-29%20131238.png)
