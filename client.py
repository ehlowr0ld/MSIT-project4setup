import sys
import requests

resp: requests.Response | None = None

if len(sys.argv) < 3:
    resp = requests.get(url="http://127.0.0.1:8000/health", timeout=(0.1, 1))
else:
    resp = requests.post(
        url="http://127.0.0.1:8000/v1/answer",
        json={sys.argv[1]: sys.argv[2]},
        timeout=(0.1, 1),
    )

print(resp.status_code)
print(resp.json())
