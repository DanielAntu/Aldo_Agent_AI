import os

from agent import *

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    model = 'gpt-4.1-mini-2025-04-14'
    while True:
        print('==============================================')
        print('Converse com Aldo IA o seu agente financeiro')
        print('==============================================')
        file = None
        
        list_conversations = load_conversations()
        print('==============================================')
        print(f'{0} -> Nova Conversa')
        for i, conversation in enumerate(list_conversations):
            print(f'{i + 1} -> {conversation["title"]}')
        print('==============================================')
        opt = input('Digite uma opção (sair ou quit para sair do programa): ')

        if opt.lower() == 'sair' or opt.lower() == 'quit':
            break

        try:
            opt = int(opt)
        except ValueError:
            print('Opção inválida.')
            clear_terminal()
            continue

        if opt > len(list_conversations) or opt < 0:
            print('Opção inválida.')
            continue

        if opt > 0:
            opt -= 1

            file = list_conversations[opt]['file']
        
        agent = FinancialAgent(
            prompt_template=prompt, 
            model=model, 
            tools=tools, 
            chat=ChatOpenAI, 
            file_history=file,
        )
        
        clear_terminal()
        print('==============================================')
        print('                 Seu Chat                     ')
        print('==============================================')
        while True:
            input_user = input('Você (quit ou sair para encerrar a conversa): ')
            print()

            if input_user.lower() == 'sair' or input_user.lower() == 'quit':
                clear_terminal()
                break

            _, ai_message = agent.run_agent(input_user)
            print(f'Aldo: {ai_message}')
            print('==============================================')

    clear_terminal()
    print('Obrigado por usar o Aldo AI Volte Sempre!')


if __name__ == "__main__":
    main()
