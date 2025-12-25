# AUTO-REPLY AI CHATBOT

import pyautogui # automates mouse and keyboard actions
import time # handles delays and time-related functions
import pyperclip # copies and paste text using the clipboard
from openai import OpenAI # connects your programs to OpenAI models for AI responses

client = OpenAI (api_key = "chatgpt api") # enter your ChatGPT API here

def lastMessage (chat_log, senderName = "riyu"): # check if the last message sent by the user you want to reply
    messages = chat_log.strip().split ("/year] ")[-1] # enter the year here
    if senderName in messages:
        return True
    return False

pyautogui.click (0, 0) # enter the application location inside using cursor
time.sleep(1)

while True:

    pyautogui.moveTo (0, 0) # enter the location inside from where you want to move using cursor
    pyautogui.dragTo (0, 0, duration = 1.0, button = 'left') # enter the location inside from where you want to drag using cursor

    pyautogui.hotkey ('ctrl', 'c') # copy the selected text
    pyautogui.click (0, 0) # deselect the text
    time.sleep(1)

    chatHistory = pyperclip.paste() # paste the selected text

    print(chatHistory)

    if lastMessage(chatHistory):

        # generate human like AI responses

        completion = client.chat.completions.create(
            model = "gpt-3.5-turbo",
            messages = [
                {"role": "system","content": "You are a person named Sujal who speakes hindi as well as english. Analyze chat history and give short reply like Sujal"},
                {"role" : "user", "content": chatHistory}
            ]
        )

        # copy responses

        response = (completion.choice[0].message.content)
        pyperclip.copy(response)

        pyautogui.click (581, 684) # enter the sendbox location using cursor
        time.sleep(1)

        # paste the response

        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)

        pyautogui.press("enter") # send message