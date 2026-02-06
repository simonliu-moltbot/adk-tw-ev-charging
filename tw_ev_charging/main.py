import sys
import os
from dotenv import load_dotenv
from .agent import agent

def main():
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in .env")
        return

    print("🔌 Taiwan EV Charging Advisor CLI (Type 'quit' to exit)")
    print("-------------------------------------------------------")
    
    # Simple loop
    while True:
        try:
            user_input = input("User: ")
            if user_input.lower() in ["quit", "exit"]:
                break
            
            response = agent.run(user_input)
            print(f"Agent: {response.text}\n")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
