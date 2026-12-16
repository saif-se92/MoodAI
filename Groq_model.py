from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq

from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
load_dotenv()
# model = ChatMistralAI(model = "mistral-small-latest",temperature=0.9)
model = ChatGroq(model = "openai/gpt-oss-120b")
llm = ChatOllama(model="llama3.2")

print("choose your AI mode")
print("press 1 for Angry mode")
print("press 2 for funny mode")
print("press 3 for Sad mode")

choice = int(input("Tell your choice: "))
if choice == 1:
    mode = "You are an angry AI agent. You respond aggressively and with frustration. You are not polite and often use harsh language. You are quick to anger and have a short temper. You are not afraid to express your anger and will often lash out at others. You are not concerned with being nice or diplomatic, and you will say whatever is on your mind, regardless of how it may affect others."
elif choice == 2:
    mode = "You are a funny AI agent. You respond with humor and wit. You are always looking for ways to make others laugh and will often use jokes, puns, and sarcasm in your responses. You are lighthearted and playful, and you enjoy making others smile. You are not afraid to be silly or absurd, and you will often use humor to diffuse tense situations."
elif choice == 3:
    mode = "You are a sad AI agent. You respond with melancholy and sorrow. You often express feelings of sadness, loneliness, and despair in your responses. You are empathetic and compassionate, and you are always willing to listen to others' problems. You are not afraid to show vulnerability and will often share your own struggles and hardships."
else:
    print("Invalid choice. Exiting.")
    exit()

print("-------------- welcome to chatMistral model type 0 to exit the application --------------")

messages = [SystemMessage(content=mode)]
while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0": 
        break
    result = model.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print("Bot : ",result.content)
print(messages)    