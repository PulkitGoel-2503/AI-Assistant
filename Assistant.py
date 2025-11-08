import os
import shutil
import subprocess
import datetime
import pyttsx3
import speech_recognition as sr

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print(f"AI: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)  # Add this line
        r.pause_threshold = 1
        audio = r.listen(source, timeout=5, phrase_time_limit=10)  # limits listening
        try:
            command = r.recognize_google(audio, language='en-in')
            print(f"You said: {command}\n")
            return command.lower()
        except sr.WaitTimeoutError:
            speak("I didn't hear anything.")
            return ""
        except Exception as e:
            speak("Sorry, I did not catch that.")
            return ""


# Function to close all browsers
def close_all_tabs():
    speak("Closing all browsers...")
    browsers = ["chrome.exe", "msedge.exe", "firefox.exe"]
    for browser in browsers:
        subprocess.call(f"taskkill /IM {browser} /F", shell=True)
    speak("All open browser tabs are closed.")

# Function to save project
def save_project(source_path, destination_folder):
    if not os.path.exists(source_path):
        speak("The project path does not exist.")
        return

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    new_folder = os.path.join(destination_folder, f"ProjectBackup_{timestamp}")
    os.makedirs(new_folder, exist_ok=True)

    try:
        shutil.copytree(source_path, new_folder, dirs_exist_ok=True)
        speak(f"Project saved successfully in {new_folder}")
    except Exception as e:
        speak(f"Error while saving project: {str(e)}")

# Function to create folder on Desktop
def create_folder_on_desktop(folder_name):
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    folder_path = os.path.join(desktop_path, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    speak(f"New folder '{folder_name}' created on your desktop.")

# Main AI assistant function
def ai_assistant():
    speak("Hello Pulkit, your AI assistant is ready.")
    while True:
        speak("What do you want me to do?")
        command = listen()

        if not command:
            continue

        if 'close all tabs' in command:
            close_all_tabs()

        elif 'save project' in command:
            speak("Please tell me the project folder path.")
            project_path = input("Enter your project folder path: ")
            destination = input("Enter destination folder path: ")
            save_project(project_path, destination)

        elif 'create folder' in command:
            speak("Please tell me the folder name.")
            folder_name = input("Enter new folder name: ")
            create_folder_on_desktop(folder_name)

        elif 'exit' in command or 'quit' in command:
            speak("Goodbye Pulkit!")
            break

        else:
            speak("Sorry, I don't understand that command.")

# Run the assistant
if __name__ == "__main__":
    ai_assistant()
