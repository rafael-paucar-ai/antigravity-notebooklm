import json

with open('C:/Users/User/.notebooklm/profiles/default/storage_state.json', encoding='utf-8') as f:
    data = json.load(f)

cookies = []
for c in data['cookies']:
    cookies.append(f"{c['name']}={c['value']}")

cookie_str = '; '.join(cookies)
with open('temp_cookies.txt', 'w', encoding='utf-8') as f:
    f.write(cookie_str)
