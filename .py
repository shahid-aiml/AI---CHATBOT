#project2 rule based ai python chatbot

import datetime
import time
name = input("swagat h, enter your name: ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning", name)
elif 11 <= presentHour <= 17:
    print("Good Afternoon", name)    
elif 17 <= presentHour <= 20:
    print("Good Evening", name) 
else:
    print("Good Night", name)    
print("namaste! welcome to your buddy chatbot")
print("you can ask me basic question, Type 'bye' to exit from the bot")

# chatbot Memory creation [dictionary of responses]

responses = {
    "hello": "Hi, welcome. How can i help you?",
    "how are you":"I am very fine. Thank you",
    "who are you": "I am smart AI chatbot",
    "motivate me":"keep going. Every bug of your project makes you a better developer",
    "happy":"great to hear that",
    "functions kya hota hai":"jakar chapter 7 padho",
}
# Method/function to get responses of chatbot

def getresponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
    return " i am not able to tell that yet. mai jald hi yeh seekh lunga"    
# take user input 
while True:
    userinput = input("please ask your question:")          
    replay= getresponseOfBot(userinput)
    print("Bot Response:", replay)

    if "bye" in userinput.lower():
        break