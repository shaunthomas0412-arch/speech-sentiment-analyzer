# Speech-to-Text and Sentiment Analysis System

## Overview

This project is a web-based Speech-to-Text and Sentiment Analysis application developed using Python and Flask. The system allows users to upload audio files in multiple formats, converts speech into text using speech recognition technology, and performs sentiment analysis on the generated transcription.

The application supports both English and Hindi audio inputs and provides a user-friendly interface for audio selection, transcription display, and sentiment analysis results.

---

## Features

* Upload audio files through a web interface
* Supports multiple audio formats:

  * WAV
  * MP3
  * M4A
  * FLAC
  * OGG
* Automatic audio preprocessing and conversion
* Speech-to-text transcription
* English and Hindi language support
* Sentiment Analysis using VADER
* Displays:

  * Transcription text
  * Sentiment classification
  * Positive score
  * Neutral score
  * Negative score
  * Compound score
* SQLite database integration for storing analysis results
* Modern responsive user interface

---

## Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap

### Backend

* Python
* Flask

### Libraries and Frameworks

* SpeechRecognition
* PyDub
* NLTK
* SQLite3
* OS

### Database

* SQLite

---

## System Architecture

1. User uploads an audio file.
2. Audio file is validated.
3. Audio is converted to WAV format if necessary.
4. Speech Recognition converts audio into text.
5. Generated text is processed using VADER Sentiment Analysis.
6. Results are displayed on the analysis page.
7. Analysis data is stored in SQLite database.

---

## Project Structure

```
speech-to-text-project/
│
├── app.py
├── database/
│   └── speech_data.db
│
├── dataset/
│   ├── english/
│   └── hindi/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   └── images/
│
├── requirements.txt
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <https://github.com/shaunthomas0412-arch/speech-sentiment-analyzer>
cd speech-to-text-project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Download NLTK Resources

```python
import nltk
nltk.download('vader_lexicon')
```

---

## Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

## Sample Output

### Transcription

```text
The quick brown fox jumps over the lazy dog.
```

### Sentiment Analysis

```text
Sentiment: POSITIVE

Positive Score: 0.61
Neutral Score: 0.39
Negative Score: 0.00
Compound Score: 0.82
```

---

## Database Storage

Each analysis result is stored in SQLite with the following details:

* Audio File Name
* Language
* Transcription
* Sentiment
* Compound Score
* Positive Score
* Neutral Score
* Negative Score

---

## Future Enhancements

* Integration of Whisper AI for higher transcription accuracy
* Real-time microphone input
* Multilingual speech recognition
* BERT-based sentiment analysis
* User authentication and history tracking
* Audio visualization dashboard
* Cloud deployment support

---

## Learning Outcomes

Through this project, the following concepts were implemented and explored:

* Speech Recognition
* Natural Language Processing (NLP)
* Sentiment Analysis
* Audio Processing
* Flask Web Development
* Database Management
* Frontend User Interface Design

---

## Author

Shaun Thomas

---

## License

This project is developed for educational and academic purposes.
