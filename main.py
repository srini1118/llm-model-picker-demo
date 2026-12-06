import json
import os
import sys
from urllib.request import Request, urlopen

DEFAULT_MODELS = [
    {'id': 'gpt-4o-mini', 'label': 'Fast and cheap'},
    {'id': 'gpt-4o', 'label': 'Balanced quality'},
    {'id': 'claude-3-5-sonnet', 'label': 'Long context'},
]

def load_models(path='models.json'):
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_MODELS

def pick_model(models):
    print()
    print('Available models:')
    for i, item in enumerate(models, 1):
        print(str(i) + '. ' + item['id'] + '  # ' + item.get('label', ''))
    while True:
        raw = input('Select model number: ').strip()
        if raw.isdigit() and 1 <= int(raw) <= len(models):
            return models[int(raw) - 1]['id']
        print('Invalid selection, try again.')

def chat(base_url, api_key, model, prompt):
    payload = json.dumps({
        'model': model,
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.2,
    }).encode('utf-8')
    req = Request(
        base_url.rstrip('/') + '/chat/completions',
        data=payload,
        headers={
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + api_key,
        },
        method='POST',
    )
    with urlopen(req, timeout=60) as resp:
        return json.load(resp)['choices'][0]['message']['content']

def main():
    base_url = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
    api_key = os.getenv('OPENAI_API_KEY', '')
    if not api_key:
        sys.exit('Set OPENAI_API_KEY first.')
    model = pick_model(load_models())
    prompt = input('Prompt: ').strip() or 'Say hello in one sentence.'
    print()
    print('[' + model + ']')
    print(chat(base_url, api_key, model, prompt))

if __name__ == '__main__':
    main()