import json
import sys
from urllib.request import Request, urlopen

base_url = sys.argv[1].rstrip("/")
measurements = {"measurements": [5.1, 3.5, 1.4, 0.2]}

request = Request(
    base_url + "/predict",
    data=json.dumps(measurements).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",)

with urlopen(request, timeout=30) as response:
    print(request.full_url)
    print(f"HTTP {response.status}")
    print(json.load(response))