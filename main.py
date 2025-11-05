import speech_recognition as sr
import webbrowser
import pyttsx3
import time
from gtts import gTTS
import pygame
import os
import musicLibrary
import requests
import pyjokes
import ollama


r = sr.Recognizer() # Recognizer class enables speech recognition
engine = pyttsx3.init() # Initializing an engine
newsapi = "a290ceafb12c4abb89b4a5f84de515c6" 

def ai_jarvis(prompt):
    response = ollama.chat(
        model='phi3',
        messages=[
            {'role': 'system', 'content': 'You are Jarvis, an intelligent voice assistant that answers clearly and politely.'},
            {'role': 'user', 'content': prompt}
        ]
    )
    return response['message']['content']

def old_speak(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 

def processCommand(c):
     print(command)
     if "open google" in c.lower():
         webbrowser.open("https://google.com")
     elif "open insta" in c.lower():
         webbrowser.open("https://instagram.com")
     elif "open youtube" in c.lower():
         webbrowser.open("https://youtube.com")
     elif "open linkedin" in c.lower():
         webbrowser.open("https://linkedin.com")
     elif "open coursera" in c.lower():
         webbrowser.open("https://coursera.org")
     elif c.lower().startswith("play"):
         song = c.lower().split(" ")[1] #Converting the string into a list of two elements and taking the second element
         link = musicLibrary.music[song]
         webbrowser.open(link)

     elif "news" in c.lower():
         r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")

         if r.status_code == 200:
             # Parse the JSON response
             data = r.json()
            
             # Extract the articles
             articles = data.get('articles', [])
             articles = data.get('articles', [])
             if not articles:
                 speak("Sorry, I couldn't find any news right now.")
             else:
                 speak("Here are the latest news headlines.")
                 for article in articles[:5]:
                      title = article.get('title', 'No title found')
                      print(title)
                      speak(title)
                      
     elif "harry potter" in c.lower() or "hogwarts" in c.lower():
          r = requests.get("https://hp-api.onrender.com/api/characters")
          if r.status_code == 200:
             data = r.json()
             # Get a random character
             import random
             character = random.choice(data)
             name = character.get('name', 'Unknown')
             house = character.get('house', 'Unknown')
             actor = character.get('actor', 'Unknown')
             speak(f"The random character is {name} from house {house}, played by {actor}.")
             print(f"The random character is {name} from house {house}, played by {actor}.")
          else:
             speak("Sorry, I couldn't reach Hogwarts right now.")

     elif "joke" in c.lower():
         joke = pyjokes.get_joke()
         speak(joke)
         print(joke)

     elif "weather" in c.lower():
         city = "Patna"  #Can later change it to dynamically ask the user
         r = requests.get(f"https://wttr.in/{city}?format=j1")
         if r.status_code == 200:
             data = r.json()
             temp = data["current_condition"][0]["temp_C"]
             desc = data["current_condition"][0]["weatherDesc"][0]["value"]
             speak(f"The current temperature in {city} is {temp}°C with {desc}.")
             print(f"{city}: {temp}°C, {desc}")

     else:
         # If nothing of these is there  ollama will respond
         # Let ollama handle the request
        output = ai_jarvis(c)
        speak(output) 
         

if __name__ == "__main__": 
      speak("Jarvis loading... ")
      while True:
        
        # obtain audio from the microphone
        #r = sr.Recognizer()

        try:  #Listen the wake word "Jarvis"
             with sr.Microphone() as source:
                  print("I'm Listening...")
                  #r.adjust_for_ambient_noise(source, duration=1)
                  audio = r.listen(source, timeout=2, phrase_time_limit=2)
             word = r.recognize_google(audio)
             print(word)
             print("Energy threshold:", r.energy_threshold)
             if(word.lower() == "jarvis"):
                  speak("Yes Sire")
                  print("Yes Sire")
                  # Listen for command
                  with sr.Microphone() as source:
                      print("Jarvis Active...")
                      audio = r.listen(source)
                      command = r.recognize_google(audio)
                      processCommand(command)
                      

        except Exception as e:
             print("Error; {0}".format(e))



