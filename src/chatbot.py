import re
import random
import json

class Chatbot:
    """
    Um Chatbot simples baseado em regras (RegEx).
    As regras são carregadas de um arquivo JSON.
    """
    
    def __init__(self, rules_path='config/rules.json'):
        """
        Inicializa o chatbot carregando as regras do arquivo JSON.
        """
        self.rules = self._load_rules(rules_path)

    def _load_rules(self, path):
        """
        Carrega o arquivo JSON de regras.
        """
        try:
            with open(path, 'r', encoding='utf-8') as f:
                rules = json.load(f)
            
            # Compila o RegEx na inicialização para melhor performance
            for rule in rules:
                # O re.IGNORECASE permite que o padrão corresponda independentemente de maiúsculas/minúsculas
                rule['compiled_pattern'] = re.compile(rule['pattern'], re.IGNORECASE)
                
            return rules
        except FileNotFoundError:
            print(f"ERRO: Arquivo de regras não encontrado em '{path}'")
            return []
        except json.JSONDecodeError:
            print(f"ERRO: Erro ao decodificar o JSON do arquivo de regras '{path}'")
            return []

    def get_response(self, user_input):
        """
        Processa a entrada do usuário e retorna uma resposta aleatória.
        """
        # Normalização não é estritamente necessária aqui, pois usamos re.IGNORECASE,
        # mas fazer um strip() é bom para remover espaços extras.
        processed_input = user_input.strip()

        for rule in self.rules:
            # Tenta encontrar o padrão compilado na entrada do usuário
            if rule['compiled_pattern'].search(processed_input):
                # Retorna uma resposta aleatória da lista
                return random.choice(rule['responses'])
        
        # Caso fallback (nunca deve ser alcançado se a regra '.*' estiver no JSON)
        return "Desculpe, meu sistema de regras falhou em responder."


if __name__ == '__main__':
    # Teste rápido de funcionalidade
    bot = Chatbot(rules_path='../config/rules.json') # Note a mudança de path para teste local
    print(bot.get_response("Oi"))
    print(bot.get_response("Como vc funciona?"))