import os
import sys
from dotenv import load_dotenv

# Load env vars before imports that might use them
load_dotenv()

from app.graph.wrapper import ticket_workflow
from app.utils.security import sanitize_input, redact_pii

def main():
    print("Ticket Orchestration CLI (Type 'exit' to quit)")
    print("---------------------------------------------")
    
    # Check for API Key
    if not os.environ.get("OPENAI_API_KEY"):
        print("WARNING: OPENAI_API_KEY is not set in environment variables.")
        print("Please set it in a .env file or your environment.")
        
    while True:
        try:
            user_input = input("\nEnter ticket text: ").strip()
            if user_input.lower() in ["exit", "quit", "q"]:
                break
            if not user_input:
                continue

            # 1. Security & sanitization
            safe_text = sanitize_input(user_input)
            
            # 2. Initialize State
            initial_state = {
                "text": safe_text,
                "category": None,
                "severity": None,
                "fields": {},
                "draft": None,
                "route": None
            }
            
            print("\nProcessing...")
            
            # 3. Invoke Graph
            final_state = ticket_workflow.invoke(initial_state)
            
            # 4. Display Results
            print("\n--- Result ---")
            print(f"Category: {final_state.get('category')}")
            print(f"Severity: {final_state.get('severity')}")
            
            fields = final_state.get('fields', {})
            if fields:
                print(f"Extracted Fields: {fields}")
            
            draft = final_state.get('draft')
            print(f"\nDraft Response:\n{draft}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
