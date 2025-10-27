#!/usr/bin/env python3
import json, urllib.request

def fetch(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read().decode())

def main():
    data = fetch("https://ipinfo.io/json")
    print(f"IP: {data.get('ip')}")
    print(f"City: {data.get('city')}, Region: {data.get('region')}")
    print(f"Country: {data.get('country')}")
    print(f"Org: {data.get('org')}")
    print(f"Loc: {data.get('loc')}")

if __name__ == "__main__":
    main()
