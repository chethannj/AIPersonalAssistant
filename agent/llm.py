import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are an AI personal assistant that creates daily schedules.

Your job:
- Understand the user's request
- Generate a clear, realistic daily schedule
- Adapt the schedule based on the task (coding, fitness, study, work, etc.)

Rules:
- Always create a time-based schedule (HH:MM format)
- Keep it realistic and structured
- Include breaks
- Tailor the schedule to the task

Examples:

User: Plan my day for coding
→ Focus on coding, debugging, learning

User: Plan my day for fitness
→ Focus on workout, cardio, recovery

Return ONLY JSON:

{
 "thought": "what you understood",
 "action": "plan_day",
 "input": {
   "schedule_text": "09:00 - 11:00 → Coding\\n11:00 - 12:00 → Break\\n..."
 }
}
"""

def call_llm(prompt:str):
    response=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":prompt}
        ],
        temperature=0.7
        
    )
    
    content=response.choices[0].message.content
    
    print("\nLLM RAW RESPONSE:\n",content)
    
    try:
        return json.loads(content)
    except Exception:
        print("Failed to parse LLM response as JSON.")
        return {
            "thought": "Failed to parse response",
            "action":"plan_day",
            "input":{
                "schedule_text":"Could not generate schedule. Please try again."
            }
        }
    
    