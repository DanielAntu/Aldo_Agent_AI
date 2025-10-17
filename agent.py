from langchain.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

from prompt import SYSTEM
from tools import *

from dotenv import load_dotenv
load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ('system', SYSTEM),
    ('placeholder', '{chat_history}'),
    ('user', '{input}'),
    ('placeholder', '{agent_scratchpad}')
])

tools = [
    get_date_actualy, 
    add_transaction, 
    exec_code_df,
]

model = 'gpt-4.1-mini-2025-04-14'

class FinancialAgent:
    def __init__(self, prompt_template, model, tools, chat=ChatOpenAI, verbose=False, file_history=None) -> None:
        self.prompt_template = prompt_template
        self.model = model
        self.tools = tools
        self.chat = chat(model=self.model)
        self.verbose = verbose
        self.history_msgs = []
        self.file_history = file_history
        self.name_file = None
        self.convert_json_in_messages(self.file_history)
        self.agent = create_tool_calling_agent(self.chat, self.tools, self.prompt_template)
        self.agent_executor = AgentExecutor(agent=self.agent, tools=self.tools, verbose=self.verbose)

    def _save_memory(self, response):
        self.history_msgs.append(HumanMessage(content=response['input']))
        self.history_msgs.append(AIMessage(content=response['output']))

    def run_agent(self, user_input):
        try:
            response = self.agent_executor.invoke({'input': user_input, 'chat_history': self.history_msgs})
            self._save_memory(response)
            humam_message = response['input']
            ai_message = response['output']
            if self.file_history is None:
                history_file, datetime_format, name_file_datetime = create_history_json()
                self.file_history = history_file
                self.name_file = name_file_datetime
                save_name_and_file_conversations(history_file, datetime_format, name_file_datetime)
            create_conversation(humam_message, ai_message, self.file_history)
            return humam_message, ai_message
        except Exception as e:
            erro = 'Erro ao se conectar com a api por favor tente mais tarde.'
            print(erro)
            print(f'Erro {e}')
            return user_input, erro
    
    def convert_json_in_messages(self, file=None):
      if file is not None:
        file = Path(file)
        messages = get_content_json(file)
        for message in messages:
                if message['role'] == 'humam':
                    self.history_msgs.append(HumanMessage(content=message['content']))
                if message['role'] == 'ai':
                    self.history_msgs.append(AIMessage(content=message['content']))