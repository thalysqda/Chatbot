# 🤖 Chatbot Simples Baseado em Regras (Melhorado)

Este projeto é uma versão melhorada e modular de um chatbot simples. Ele demonstra o uso de **Expressões Regulares (RegEx)** em conjunto com uma estrutura de dados **JSON** para criar um sistema de diálogo escalável baseado em regras.

## ✨ Destaques da Arquitetura

* **Separação de Preocupações:** O código de lógica (`src/chatbot.py`) está separado da configuração de regras (`config/rules.json`).
* **Modularidade (Orientação a Objetos):** A lógica do chatbot está encapsulada em uma classe Python, facilitando a reutilização e o teste.
* **Performance:** Os padrões RegEx são pré-compilados na inicialização para respostas mais rápidas.
* **Flexibilidade:** Utiliza `re.IGNORECASE` para que o bot não se importe com a capitalização das letras.

## 📁 Estrutura do Projeto