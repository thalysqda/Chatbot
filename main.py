import os
from src.chatbot import Chatbot

# Determina o caminho para o arquivo de regras de forma dinâmica
# para garantir que funcione independentemente de onde o script é executado.
RULES_PATH = os.path.join(os.path.dirname(__file__), 'config', 'rules.json')

def iniciar_chat():
    """
    Função principal para iniciar a interface de chat.
    """
    # Inicializa o chatbot. Passamos o caminho correto para o config.
    bot = Chatbot(rules_path=RULES_PATH)
    
    if not bot.rules:
        print("\nO Chatbot não pôde carregar as regras. Verifique os arquivos de configuração.")
        return

    print("=" * 40)
    print("🤖 Chatbot Simples (Baseado em Regras)")
    print("Digite 'sair' a qualquer momento para terminar.")
    print("=" * 40)

    while True:
        try:
            entrada_usuario = input("Você: ")
            
            if entrada_usuario.lower().strip() in ['sair', 'exit', 'quit']:
                print("Chatbot: Tchau! Foi um prazer conversar.")
                break
            
            resposta = bot.get_response(entrada_usuario)
            print(f"Chatbot: {resposta}")

        except EOFError: # Ctrl+D ou Ctrl+Z
            print("\nChatbot: Fim de sessão. Até a próxima!")
            break
        except Exception as e:
            print(f"Ocorreu um erro: {e}")
            break

if __name__ == "__main__":
    iniciar_chat()