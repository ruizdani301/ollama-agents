from langchain_ollama import OllamaLLM       

llm = OllamaLLM(model="mistral")

print("Hola como puedo ayudarte")
while True:
    user_input = input("Tu: ")
    if user_input.lower() in ["exit", "quit", "salir"]:
        print("Hata luego, estare aqui para ayudarte!")
        break
    response = llm.invoke(user_input)
    print(f"Ollama: {response}")