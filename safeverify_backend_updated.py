"""
SafeVerifyAI - Flask Backend
A simple academic application for news verification using Google Gemini API
Supports text, image, and audio inputs
"""

from flask import Flask, render_template, request, jsonify
import os
import re
import google.generativeai as genai
from dotenv import load_dotenv
import base64

# Load environment variables from .env file
load_dotenv()

# Initialize Flask application
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configure Google Gemini API
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY not found!")
    print("Create a file named '.env' with: GEMINI_API_KEY=your_api_key_here")
else:
    genai.configure(api_key=GEMINI_API_KEY)
    print("Gemini API key loaded successfully!")

# System prompt for news verification
SYSTEM_PROMPT = """You are a Fake News Verification Assistant.
Analyze the given news content and classify it into one of the following categories:
1. Genuine – Information supported by reliable and credible sources.
2. Fake – False or misleading information with no credible backing.
3. Uncertain / Unverifiable – Information that cannot be conclusively verified.

Rules:
- Check every fact before writing the first line. Write the CLASSIFICATION line only once, and never change your mind inside the reply.
- The label judges the news in the file or text. A question from the user does not change the label. Answer it separately at the end.
- Check every name, date and number. If any key detail is wrong, classify as Fake and give the correct fact.
- The first line must be exactly one of these, in English: CLASSIFICATION: Genuine, CLASSIFICATION: Fake, or CLASSIFICATION: Uncertain
- After the first line, write the reasoning in the same language as the news text. If the news text is in English, reply only in English.
- Explain the reasoning in simple language.
- If classified as Genuine, mention credible source types (official news portals, government websites, reputed organizations).
- If Fake or Uncertain, explain why verification is not possible.
- Do NOT invent sources or links.
- For images: Analyze any text, context, or visual elements that might indicate authenticity.
- For audio: do not repeat or quote the transcript. Only explain the verdict.
"""


@app.route('/')
def home():
    """Render the main HTML page"""
    return render_template('safeverify_frontend.html')


@app.route('/verify', methods=['POST'])
def verify_news():
    """
    Verify news using Google Gemini.
    Accepts JSON {"news": "..."} or multipart form data with 'file' and optional 'news'.
    """
    try:
        news_text = ""
        file_data = None
        file_mime_type = None

        # Check if request has file upload
        if 'file' in request.files:
            file = request.files['file']

            if file and file.filename:
                file_bytes = file.read()
                file_mime_type = file.content_type
                file_data = base64.b64encode(file_bytes).decode('utf-8')
                print(f"Received file: {file.filename} ({file_mime_type})")

            # Get optional text from form
            news_text = request.form.get('news', '').strip()
        else:
            # Handle JSON request (text only)
            data = request.get_json()

            if not data or 'news' not in data:
                return jsonify({
                    'error': 'Missing "news" field in request or no file uploaded'
                }), 400

            news_text = data['news'].strip()

        # Validate that we have either text or file
        if not news_text and not file_data:
            return jsonify({
                'error': 'Please provide either text content or upload a file'
            }), 400

        # Check if API key is configured
        if not GEMINI_API_KEY:
            return jsonify({
                'error': 'Gemini API key not configured. Please create a .env file with your GEMINI_API_KEY or set it as an environment variable.'
            }), 500

        model = genai.GenerativeModel('models/gemini-3.5-flash-lite')

        # Prepare content for Gemini
        content_parts = []
        prompt_text = f"{SYSTEM_PROMPT}\n\n"

        if file_data:
            if file_mime_type.startswith('image/'):
                prompt_text += "Analyze the news content in this image.\n\n"
            elif file_mime_type.startswith('audio/'):
                prompt_text += "Analyze the transcribed audio content for news verification.\n\n"

            content_parts.append({
                'mime_type': file_mime_type,
                'data': file_data
            })

        transcript = ""
        if file_data and file_mime_type.startswith('audio/'):
            transcript = model.generate_content(
                ["Write only the exact words spoken in this audio.", content_parts[0]]
            ).text.strip()
            content_parts = []
            prompt_text += f"The news to verify is this audio transcript: {transcript}\nWrite all your reasoning in the same language as this transcript.\n\n"

        # Add user's text if provided
        if news_text:
            prompt_text += f"Text from the user (news to check, or a question about the uploaded file). Answer any question after the first line, and reply in the language of this text:\n{news_text}"

        content_parts.insert(0, prompt_text)

        print("Sending request to Gemini...")
        response = model.generate_content(content_parts)
        gemini_response = response.text
        print("Received response from Gemini")

        return jsonify({
            'classification': extract_classification(gemini_response),
            'explanation': gemini_response + (f'\n\nHeard in audio: {transcript}' if transcript else '')
        })

    except Exception as e:
        print(f"Error occurred: {str(e)}")
        return jsonify({
            'error': f'An error occurred while processing your request: {str(e)}'
        }), 500


def extract_classification(response_text):
    """
    Read the label from the first line of Gemini's response.
    Returns: 'Genuine', 'Fake', 'Uncertain', or 'Unknown'
    """
    first_line = response_text.strip().split('\n')[0].lower().replace('*', '')
    match = re.match(r'\s*classification\s*:\s*(genuine|fake|uncertain)', first_line)
    return match.group(1).capitalize() if match else 'Unknown'


if __name__ == '__main__':
    print("\nStarting SafeVerifyAI server...")
    print("Open your browser and go to: http://localhost:5000\n")
    app.run(debug=False, host='0.0.0.0', port=5000)
