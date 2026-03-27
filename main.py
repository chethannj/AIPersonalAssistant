from agent.agent import AssistantAgent

agent=AssistantAgent()

while True:
    user_input=input("\nEnter your goal for the day: ")
    
    if user_input=="exit":
        break
    
    agent.run(user_input)