from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS

from functions import load_conversations, get_content_json
from utils import get_file_name, convert_messages_to_list
from agent import *

app = Flask(__name__)
CORS(app)

@app.route('/conversations')
def get_conversations():
    conversations = load_conversations()
    return jsonify(conversations)

@app.route('/conversation/<string:name>')
def get_conversation(name):
    file = get_file_name(name)
    if not file:
        return jsonify({'erro': 'Não encontramos conversa aqui Por favor inicie uma conversa.'}), 404
    file = Path(file)
    conversation = get_content_json(file)
    return jsonify(conversation)

@app.route('/chat', methods=['POST'])
def chat_ai():
    file = None
    search = request.args.get('conv')
    data: dict = request.get_json()
    if search:
        file = get_file_name(search)
        if not file:
            return jsonify({'erro': 'Não encontramos conversa aqui Por favor inicie uma conversa.'}), 404
        file = Path(file)

    if not data.get('input'):
        return jsonify({'erro': 'Você precisa perguntar alguma coisa.'}), 400
    
    user_input = data['input']
    agent = FinancialAgent(
        prompt_template=prompt, 
        model=model, 
        tools=tools,  
        file_history=file,
    )

    humam_message, ai_message = agent.run_agent(user_input)
    if humam_message is None or ai_message is None:
        return jsonify({'erro': 'Erro ao se conectar com a api por favor tente mais tarde.'}), 500
    
    if agent.name_file is None:
        name_file = search
    else:
        name_file = agent.name_file
    
    response = {
        'input': humam_message,
        'output': ai_message,
        'name': name_file,
        'messages': convert_messages_to_list(agent.history_msgs)
    }

    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)