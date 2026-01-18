from chatbot import execute_chatbot_chain


def main():
    try:
        chatbot_chain, session_id = execute_chatbot_chain("google")
    except Exception as e:
        print(f"Erro ao inicializar o chatbot: {e}")
        return
    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit", "bye", "goodbye", "sair", "encerrar"]:
            break
        try:
            response = chatbot_chain.invoke(
                {"input": user_input},
                config={"configurable": {"session_id": session_id}},
            )
            print("Bot:", response, "\n\n")
        except Exception as e:
            print(f"Erro ao processar sua mensagem: {e}. Tente novamente.\n")


if __name__ == "__main__":
    main()
