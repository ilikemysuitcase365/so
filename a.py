import os
import google.generativeai as g
from google.generativeai import types
client = g.configure(api_key="AIzaSyAfQFi3TK_-JbRXkr6OIuJQ6q33bosuWMk")
def generate_response(prompt, temperature=0.3):
  """Generate a response"""
  try:
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
    response = client.models.generate_content(model="gemini-2.0-flash",contents=contents, temperature=temperature)
    return response.text
  except Exception as e:
    return f"Error: {str(e)}"
def bias_mitigation_activity():
  """Coducts the bias mitigation actiity """
  print("\nBias Mitigation Activity\n")
  prompt = input("Enter a prompt to explore bias")
  initial_response = generate_response(prompt)
  print(f"\nInitial AI Response:{initial_response}")
  modified_prompt = input("Modify the prompt to mitigate bias:")
  modified_response = generate_response(modified_prompt)
  print(f"\nModified AI Response:{modified_response}")
def token_limit_activity():
   """Conducts the token limit activity"""
   print("\nToken Limit Activity\n")
   long_prompt = input("Enter a prompt to explore token limits:")
   long_response = generate_response(long_prompt)
   print(f"\nAI Response:{long_response}")
   short_prompt = input("Enter a shorter prompt:")
   short_response = generate_response(short_prompt)
   print(f"\nAI Response:{short_response}")
def run_activity():
   """Runs the selected activity"""
   print("Welcome to the AI Bias and Token Limit Exploration Tool!")
   print("1. Bias Mitigation Activity")
   print("2. Token Limit Activity")
   choice = input("Enter your choice (1 or 2):")
   if choice == "1":
     bias_mitigation_activity()
   elif choice == "2":
     token_limit_activity()
   else:
     print("Invalid choice. Please try again.")
if __name__ == "__main__":
   run_activity()