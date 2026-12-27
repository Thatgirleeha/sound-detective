import streamlit as st
import speech_recognition as sr
import pyttsx3
st.set_page_config(page_title="Voice Assistant", page_icon="🎤", layout="centered")
st.title("🎤 Voice Assistant")
st.write("This is a simple voice assistant built with Streamlit, SpeechRecognition, and pyttsx3. You can speak to it and it will respond back to you.")
#function for chatbot response
def get_response(text):
    text=text.lower()
    if "hello" in text:
        return "Hello! How can I help you today?"
    elif "how are you" in text:
        return "I'm doing well, thank you for asking!"
    elif "what is your name" in text:
        return "My name is Voice Assistant."
    elif "what time is it" in text:
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        return "The current time is " + current_time
    else:
        return "I'm sorry, I don't understand what you're saying."
#record button
if st.button("Record"):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.write("Listening...")
        audio = r.listen(source)
        #recognize the speech using Google Speech Recognition
        try:
            text = r.recognize_google(audio)
            st.write("You said: " + text)
            #get the response from the chatbot
            response = get_response(text)
            st.write("Assistant: " + response)
            #speak the response
            engine = pyttsx3.init()
            engine.say(response)
            engine.runAndWait()
        except sr.UnknownValueError:
            st.write(" My Apologies, I could not understand audio")

