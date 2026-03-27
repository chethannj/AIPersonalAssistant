from agent.llm import call_llm
from agent.tools import TOOLS
from agent.schema import AgentAction


class AssistantAgent:
    
    def run(self,user_input):
        
        print("\nUSER INPUT:\n",user_input)
        
        prompt= f"""User Request: {user_input}"""
        
        response=call_llm(prompt)
        
        action=AgentAction(**response)
        
        print("\nAGENT THOUGHT:\n",action.thought)
        
        input_data=action.input
        
        if "query" in input_data:
            input_data["task"]=input_data.pop("query")
            
        result=TOOLS["plan_day"](**input_data)
        
        print("\n SCHEDULE:\n")
        
        print(result)