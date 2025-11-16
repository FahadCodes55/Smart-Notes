import google.generativeai as genai
import speech_recognition as sr
from gtts import gTTS
import simpleaudio as sa
import time

Key = 'AIzaSyDNfPbV8BmnOU8KbvagY7IwMnbZunz6R-g'
genai.configure(api_key=Key)
model = genai.GenerativeModel('gemini-2.5-flash')


def main():

    speech_rec = sr.Recognizer()  # For Speech Recognizer
    mic = sr.Microphone()  # For Audio Source -> Microphone

    print('Hello Dear! Say something to start the conversation')
    print("Say 'quit' | 'bye' to end this session")

    try:
        while True:
            with mic as source:
                speech_rec.adjust_for_ambient_noise(source)
                print('Listening...')
                audio = speech_rec.listen(source)

            # Google Web Speech API
            user = speech_rec.recognize_google(audio)
            print(f'You said: {user}')

            # For Quit Command
            if user.lower() in ['quit', 'bye', 'goodbye']:
                print('Session End')
                break

            # For Gemini API Interaction
            response = model.generate_content(user)
            bot_reply = response.text
            print(f'Bot said: {bot_reply}')

            # For Text to Speech
            gtts = gTTS(text=bot_reply, lang='en')
            audio_data = gtts.get_audio_data()

            # Play the raw audio data using simpleaudio
            wave_obj = sa.WaveObject(audio_data, num_channels=2, bytes_per_sample=2, sample_rate=24000)
            play_obj = wave_obj.play()
            play_obj.wait_done()  # Wait until the sound has finished playing

            time.sleep(1)

    except sr.UnknownValueError:
        # Handle cases where speech is not recognized
        print("Sorry, I could not understand what you said.")
        error_gtts = gTTS(text="Sorry, I could not understand that. Please try again.", lang='en')
        error_audio_data = error_gtts.get_audio_data()
        error_wave_obj = sa.WaveObject(error_audio_data, num_channels=2, bytes_per_sample=2, sample_rate=24000)
        error_play_obj = error_wave_obj.play()
        error_play_obj.wait_done()

    except sr.RequestError as e:
        # Handle API errors
        print(f"Could not request results from Google Speech Recognition service; {e}")


if __name__ == '__main__':
    main()