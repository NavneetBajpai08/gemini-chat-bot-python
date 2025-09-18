import google.generativeai as genai

API_KEY="AIzaSyAfTi8nLQ0tal4wcwDf_8rbdBtTgJ2UTck"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
chat=model.start_chat()
print("chat with Gemini1! Type 'exit' to quit. ")
while True:
    user_input = input("you: ")
    if user_input.lower()=='exit':
        break
    response=chat.send_message(user_input)
    print("Gemini:", response.text)