import json
from pathlib import Path
from datetime import datetime

def format_date(day: int, month: int, year: int) -> str:
    return f'{day:02d}/{month:02d}/{year}'

def get_content_json(file: str) -> list:
    with open(file, 'r', encoding='utf-8') as f:
        transactions = json.loads(f.read())
    return transactions

def add_content_json(file: str, content: list):
    with open(file, 'w', encoding='utf-8') as f:
        json.dump(content, f, ensure_ascii=False, indent=4)

def create_dir_json(dir: str, file: str):
    # Caminho para a pasta 'arquivo_teste/transactions'
    dir_created = Path("arquivos") / dir
    dir_created.mkdir(parents=True, exist_ok=True)

    # Caminho para o arquivo 'transaction.json'
    file_created = dir_created / f'{file}.json'

    # Cria o arquivo se ele não existir
    if not file_created.exists():
        file_created.write_text("[]", encoding="utf-8")

    return file_created

def create_history_json():
    datetime_format, name_file_datetime = get_date_hour()
    history_file = create_dir_json('historys', name_file_datetime)
    return history_file, datetime_format, name_file_datetime

def create_conversation(input, output, file):
    list_conversation = get_content_json(file)
    
    humam = {'role': 'humam', 'content': input}
    ai = {'role': 'ai', 'content': output}
    list_conversation.append(humam)
    list_conversation.append(ai)

    add_content_json(file, list_conversation)
    

def get_date_hour():
    today = datetime.today()
    day = today.day
    month = today.month
    year = today.year
    hour = today.hour
    minute = today.minute
    
    datetime_format = f'{day:02d}/{month:02d}/{year} {hour:02d}:{minute:02d}'
    name_file_datetime = f'{day}_{month}_{year}_{hour}_{minute}'

    return datetime_format, name_file_datetime

def save_name_and_file_conversations(history_file, datetime_format, name_file_datetime):
    conversations_file = create_dir_json('conversations_dir', 'conversations')
    conversations = get_content_json(conversations_file)
    
    name_file = {'title': datetime_format, 'file': str(history_file), 'name': name_file_datetime}
    conversations.append(name_file)

    add_content_json(conversations_file, conversations)

def load_conversations():
    try:
        file = Path('arquivos') / 'conversations_dir' / 'conversations.json'
        conversations_list = get_content_json(file)
    except FileNotFoundError:
        conversations_list = []

    return conversations_list