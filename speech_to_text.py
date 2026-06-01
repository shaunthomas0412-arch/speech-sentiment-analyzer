import speech_recognition as sr
from pydub import AudioSegment
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
import sqlite3
import os

nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()

print("===== Speech-to-Text + VADER Sentiment =====")


conn = sqlite3.connect(
    "database/speech_data.db"
)

cursor = conn.cursor()


audio_path = input(
    "Enter audio file path: "
)

output_file = input(
    "Enter output text file: "
)

print("\nSelect Language:")
print("1. English")
print("2. Hindi")

choice = input(
    "Enter choice: "
)

if choice == "1":

    language_code = "en-IN"

elif choice == "2":

    language_code = "hi-IN"

else:

    print("Invalid choice.")
    exit()

# ==========================================
# Check file existence
# ==========================================

if not os.path.exists(audio_path):

    print("Audio file not found.")
    exit()

# ==========================================
# Supported audio formats
# ==========================================

supported_formats = [
    ".mp3",
    ".wav",
    ".m4a",
    ".flac",
    ".ogg"
]

file_extension = os.path.splitext(
    audio_path
)[1].lower()

if file_extension not in supported_formats:

    print("Unsupported audio format.")
    exit()

# ==========================================
# Convert audio to WAV automatically
# ==========================================

converted_wav = "temp_converted.wav"

try:

    if file_extension != ".wav":

        print("\nConverting audio...\n")

        audio = AudioSegment.from_file(
            audio_path
        )

        # Improve speech recognition
        audio = audio.set_channels(1)

        audio = audio.set_frame_rate(
            16000
        )

        audio.export(
            converted_wav,
            format="wav"
        )

        audio_path = converted_wav

except Exception as e:

    print(
        f"Audio conversion failed: {e}"
    )

    exit()

# ==========================================
# Speech Recognition
# ==========================================

recognizer = sr.Recognizer()

try:

    # ==============================
# Speech Recognition
# ==============================

    with sr.AudioFile(audio_path) as source:

        recognizer.adjust_for_ambient_noise(
            source,
            duration=0.5
        )

        audio_duration = source.DURATION

        print(
            f"Audio Duration: {round(audio_duration, 2)} seconds"
        )

        # ==================================
        # SHORT AUDIO (<30 sec)
        # ==================================

        if audio_duration < 30:

            print(
                "\nUsing normal recognition mode..."
            )

            audio_data = recognizer.record(source)

            text = recognizer.recognize_google(

                audio_data,
                language=language_code

            ).strip()

        # ==================================
        # LONG AUDIO (>=30 sec)
        # ==================================

        else:

            print(
                "\nUsing chunk processing mode..."
            )

            chunk_duration = 15

            full_text = []

            processed_texts = set()

            number_of_chunks = int(
                audio_duration // chunk_duration
            ) + 1

            for i in range(number_of_chunks):

                try:

                    audio_chunk = recognizer.record(
                        source,
                        duration=chunk_duration
                    )

                    recognized_text = recognizer.recognize_google(

                        audio_chunk,

                        language=language_code

                    ).strip()

                    # Ignore tiny chunks
                    if len(
                        recognized_text.split()
                    ) < 2:

                        continue

                    # Remove duplicates
                    if (
                        recognized_text.lower()
                        in processed_texts
                    ):

                        continue

                    processed_texts.add(
                        recognized_text.lower()
                    )

                    full_text.append(
                        recognized_text
                    )

                    print(
                        f"Chunk {i+1}: {recognized_text}"
                    )

                except sr.UnknownValueError:

                    continue

                except Exception as e:

                    print(
                        f"Chunk Error: {e}"
                    )

            text = " ".join(full_text)

        # ==================================
        # FINAL CLEANUP
        # ==================================

        words = text.split()

        clean_words = []

        for word in words:

            if (
                len(clean_words) == 0
                or clean_words[-1].lower()
                != word.lower()
            ):

                clean_words.append(word)

        text = " ".join(clean_words)

        text = text.strip()

        if len(text) == 0:

            raise Exception(
                "No valid speech detected."
            )

        # ==================================
        # DISPLAY TRANSCRIPTION
        # ==================================

        print(
            "\n===== Transcription =====\n"
        )

        print(text)

        # ==================================
        # Save transcription
        # ==================================

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(
                "===== Transcription =====\n\n"
            )

            f.write(text)

        # ==================================
        # VADER Sentiment Analysis
        # ==================================

        print(
            "\nPerforming sentiment analysis...\n"
        )

        scores = sia.polarity_scores(text)

        compound = scores['compound']

        positive = scores['pos']

        neutral = scores['neu']

        negative = scores['neg']

        # ==================================
        # Sentiment classification
        # ==================================

        if compound >= 0.05:

            sentiment = "POSITIVE"

        elif compound <= -0.05:

            sentiment = "NEGATIVE"

        else:

            sentiment = "NEUTRAL"

        # ==================================
        # Display results
        # ==================================

        print(
            "===== Sentiment Analysis ====="
        )

        print(
            f"Sentiment: {sentiment}"
        )

        print(
            f"Compound Score: {compound}"
        )

        print(
            f"Positive Score: {positive}"
        )

        print(
            f"Neutral Score: {neutral}"
        )

        print(
            f"Negative Score: {negative}"
        )

        # ==================================
        # Save results to file
        # ==================================

        with open(
            output_file,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                "\n\n===== Sentiment Analysis =====\n"
            )

            f.write(
                f"Sentiment: {sentiment}\n"
            )

            f.write(
                f"Compound Score: {compound}\n"
            )

            f.write(
                f"Positive Score: {positive}\n"
            )

            f.write(
                f"Neutral Score: {neutral}\n"
            )

            f.write(
                f"Negative Score: {negative}\n"
            )

        # ==================================
        # Store results in database
        # ==================================

        cursor.execute("""

        INSERT INTO speech_analysis (

            audio_file,
            language,
            transcription,
            sentiment,
            compound_score,
            positive_score,
            neutral_score,
            negative_score

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            audio_path,
            language_code,
            text,
            sentiment,
            compound,
            positive,
            neutral,
            negative

        ))

        conn.commit()

        print(
            "\nResults stored in database."
        )

        print(
            f"\nResults saved to {output_file}"
        )

except sr.UnknownValueError:

    print(
        "Speech Recognition could not understand audio."
    )

except sr.RequestError as e:

    print(
        f"Could not request results: {e}"
    )

except Exception as e:

    print(f"Error: {e}")

finally:

    # ==================================
    # Delete temporary WAV file
    # ==================================

    if os.path.exists(converted_wav):

        try:
            os.remove(converted_wav)

        except:
            pass

    # ==================================
    # Close database connection
    # ==================================

    conn.close()