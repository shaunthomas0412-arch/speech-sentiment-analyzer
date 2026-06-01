from flask import Flask, render_template, request
from flask import send_from_directory
import speech_recognition as sr
from pydub import AudioSegment
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
import os

nltk.download('vader_lexicon')

app = Flask(__name__)

sia = SentimentIntensityAnalyzer()

# ==========================================
# Home Page
# ==========================================

@app.route('/')

def index():

    files = []

    dataset_path = 'dataset'

    for language in os.listdir(dataset_path):

        language_folder = os.path.join(
            dataset_path,
            language
        )

        if os.path.isdir(language_folder):

            for file in os.listdir(language_folder):

                files.append({

                    'name': file,

                    'language': language,

                    'path': os.path.join(
                        language,
                        file
                    )
                })

    return render_template(
        'index.html',
        files=files
    )

# ==========================================
# Analyze Audio
# ==========================================

@app.route('/analyze', methods=['POST'])

def analyze():

    try:

        # ==========================================
        # Get form data
        # ==========================================

        filename = request.form.get('filename')

        language = request.form.get('language')

        print(f"Received File: {filename}")

        print(f"Received Language: {language}")

        # ==========================================
        # Validate inputs
        # ==========================================

        if not filename or not language:

            return "Missing filename or language"

        # ==========================================
        # File path
        # ==========================================

        file_path = os.path.join(
            'dataset',
            language,
            filename
        )

        print(f"Full Path: {file_path}")

        # ==========================================
        # Check file existence
        # ==========================================

        if not os.path.exists(file_path):

            return f"File not found: {file_path}"

        recognizer = sr.Recognizer()

        temp_wav = 'temp.wav'

        # ==========================================
        # Convert audio
        # ==========================================

        print("Converting audio...")

        audio = AudioSegment.from_file(
            file_path
        )

        audio = audio.set_channels(1)

        audio = audio.set_frame_rate(16000)

        audio = audio.normalize()

        audio.export(
            temp_wav,
            format='wav'
        )

        print("Audio converted.")

        # ==========================================
        # Speech recognition
        # ==========================================

        with sr.AudioFile(temp_wav) as source:

            audio_data = recognizer.record(source)

            language_code = (
                'hi-IN'
                if language == 'hindi'
                else 'en-IN'
            )

            print(
                f"Using language code: {language_code}"
            )

            text = recognizer.recognize_google(

                audio_data,

                language=language_code
            )

        print(f"Transcription: {text}")

        # ==========================================
        # Sentiment Analysis
        # ==========================================

        scores = sia.polarity_scores(text)

        compound = scores['compound']

        if compound >= 0.05:

            sentiment = 'POSITIVE'

        elif compound <= -0.05:

            sentiment = 'NEGATIVE'

        else:

            sentiment = 'NEUTRAL'

        print(f"Sentiment: {sentiment}")

        # ==========================================
        # Delete temp file
        # ==========================================

        if os.path.exists(temp_wav):

            os.remove(temp_wav)

        # ==========================================
        # Return result page
        # ==========================================

        return render_template(

            'result.html',

            filename=filename,

            language=language,

            transcription=text,

            sentiment=sentiment,

            compound=scores['compound'],

            positive=scores['pos'],

            neutral=scores['neu'],

            negative=scores['neg']
        )

    except sr.UnknownValueError:

        return "Speech Recognition could not understand audio."

    except sr.RequestError as e:

        return f"Speech Recognition API error: {e}"

    except Exception as e:

        return f"Error occurred: {e}"

@app.route('/dataset/<path:filename>')

def dataset_files(filename):

    return send_from_directory(
        'dataset',
        filename
    )

if __name__ == '__main__':

    app.run(debug=True)