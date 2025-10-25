from transformers import pipeline

chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")

print("🤖 twis is ready! 'exit' is quit.\n")

history = []

while True:
    user_input = input("you: ")
    
    if user_input.lower() in ["exit", "chiqish", "stop"]:
        print("Chat is end 👋")
        break

    
    prompt = " ".join(history[-3:]) + " User: " + user_input + " AI:"
    
    response = chatbot(prompt, max_length=150, pad_token_id=50256)
    answer = response[0]["generated_text"]

    ai_reply = answer.replace(prompt, "").strip()

    print("AI:", ai_reply)
    
    history.append(user_input)
    history.append(ai_reply)




