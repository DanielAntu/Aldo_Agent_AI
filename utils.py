from functions import load_conversations
from agent import *

def get_file_name(name):
    conversations = load_conversations()
    conversation = None
    if len(conversations) > 0:
        for conv in conversations:
            if name == conv['name']:
                conversation = conv['file']
                break
    
    return conversation

def convert_messages_to_list(messages):
    list_messages = []
    for message in messages:
        if isinstance(message, HumanMessage):
            list_messages.append({'role': 'humam', 'content': message.content})
        if isinstance(message, AIMessage):
            list_messages.append({'role': 'ai', 'content': message.content})
    return list_messages

if __name__ == '__main__':
    lista = [HumanMessage(content='Olá como vai?', additional_kwargs={}, response_metadata={}), AIMessage(content='Olá! Vou bem, obrigado por perguntar. Em que posso ajudar você hoje? Quer registrar alguma receita ou despesa, consultar suas transações, ou algo mais relacionado às suas finanças?', additional_kwargs={}, response_metadata={})]
    print(get_file_name('13_10_2025_10_23'))
    print(get_file_name('13_10_2025_10_24'))
    print()
    print(convert_messages_to_list(lista))