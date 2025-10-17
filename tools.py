from datetime import date
from pathlib import Path

from langchain.agents import tool
from langchain_experimental.utilities import PythonREPL
from pydantic import BaseModel, Field

import pandas as pd

from functions import *

class AddTransaction(BaseModel):
    """
    Esquema de argumentos para adicionar uma transação financeira via LLM.

    Campos:
        date (str): A data de hoje no formato dd/mm/YYYY.
        type_transaction (str): O tipo da transação, podendo ser 'receita' para lucros ou 'despesa' para gastos.
        value (float): O valor da transação.
        description (str): Uma descrição detalhada da transação.

    Use este esquema para garantir que todas as informações necessárias para registrar uma transação estejam presentes e corretamente formatadas.
    """
    date: str = Field(description='A data de hoje no formato dd/mm/YYYY')
    type_transaction: str = Field(description='O tipo da transação que pode ser receita caso for lucro e despesa caso foi gasto')
    value: float = Field(description='O valor da transação')
    description: str = Field(description='A descrição da transação')

@tool
def get_date_actualy() -> str:
    """
    Instrução para LLM: Esta função retorna a data atual no formato de três strings separadas: dia, mês e ano.
    Use esta função para obter a data de hoje de forma padronizada, por exemplo, para registrar transações ou gerar relatórios.
    Saída: (dia: str, mês: str, ano: str)
    """
    today = date.today()
    day = today.day
    month = today.month
    year = today.year
    return format_date(day, month, year)

@tool(args_schema=AddTransaction)
def add_transaction(date: str=None, type_transaction: str=None, value: float=None, description: str=None) -> str:
    """
    Instrução para LLM: Esta função adiciona uma nova transação financeira (receita ou despesa) a um arquivo JSON.
    Parâmetros:
        - date (str): Data da transação no formato 'dd/mm/aaaa'.
        - type_transaction (str): Tipo da transação, podendo ser 'receita' ou 'despesa'.
        - value (float): Valor da transação.
        - description (str): Descrição detalhada da transação.
    A função salva a transação no arquivo 'arquivo_teste/transactions/transaction.json'. 
    Caso algum parâmetro obrigatório não seja informado, retorna uma mensagem de erro correspondente.
    Ao salvar com sucesso, retorna uma mensagem de confirmação.
    """

    transaction_file = create_dir_json('transactions', 'transaction')

    transactions = get_content_json(transaction_file)

    if not date:
        return json.dumps({'erro': 'Por favor diga qual é a data de hoje.'}, ensure_ascii=False)
    
    if not type_transaction:
        return json.dumps({'erro': 'Por favor precisamos saber o tipo da transação se é receita ou despesa.'}, ensure_ascii=False)
    
    if not value:
        return json.dumps({'erro': 'Por favor diga o valor da transação.'}, ensure_ascii=False)
    
    if not description:
        return json.dumps({'erro': 'Por favor faça uma descrição da transação.'}, ensure_ascii=False)

    transaction = {
        'data': date,
        'tipo da transação': type_transaction,
        'valor': float(value),
        'descrição': description
    }
    transactions.append(transaction)
    add_content_json(transaction_file, transactions)
    return json.dumps({'success': 'Sua transação foi salva com sucesso.'}, ensure_ascii=False)

@tool
def exec_code_df(code_llm):
    """
    Esta função permite realizar consultas analíticas sobre transações financeiras salvas em JSON,
    convertendo-as automaticamente para um DataFrame pandas. O código passado em `code_llm` é executado 
    no contexto desse DataFrame já preparado.

    Parâmetros:
    - code_llm (str): código Python (utilizando pandas) gerado pela LLM para consultar, filtrar, agregar 
      ou analisar as transações presentes. Use sempre o DataFrame `df`, cujas colunas são:
        - "data"
        - "tipo da transação"
        - "valor"
        - "descrição"

    Observações Importantes:
    - Não inclua importação do pandas; isso já é feito automaticamente.
    - Não é necessário converter a coluna "data" para datetime; já está convertida.
    - Utilize apenas recursos de pandas e numpy para análise dos dados.
    - Sempre utilize o comando print para retornar resultados.
    """
    file_name = Path('arquivos') / 'transactions' / 'transaction.json'
    if file_name.exists():
        data = get_content_json(file_name)
    else:
        data = []
    code_ = f'''
import pandas as pd
data = {data}
df = pd.DataFrame(data)
df['data'] = pd.to_datetime(df['data'], dayfirst=True)
{code_llm}
'''
    
    code = PythonREPL().run(code_)
    return code