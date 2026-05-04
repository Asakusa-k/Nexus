import requests
import re

r = requests.get('https://nexus-six-kappa-43.vercel.app')
match = re.search(r'src="(/assets/index-[^"]+\.js)"', r.text)
if match:
    js_url = 'https://nexus-six-kappa-43.vercel.app' + match.group(1)
    js_code = requests.get(js_url).text
    baseURL_match = re.search(r'baseURL:([^,}]+)', js_code)
    if baseURL_match:
        print("FOUND BASE URL: ", baseURL_match.group(1))
    else:
        print("BASE URL NOT FOUND")
