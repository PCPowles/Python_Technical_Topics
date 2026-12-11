import requests

## no worky --> api_url = "https://shibe.online/api/shibes?count=1"
# api_url = "https://dog.ceo/api/breed/shiba/images/random"
api_url = "https://dog.ceo/api/breed/shiba/images"

response = requests.get(api_url)
print(f"Response status code is: {response.status_code}")

response_json = response.json()
print(response_json)


params = {"count": 10}
api_response = requests.get(api_url, params=params)
print(f"API Response Status Code is {api_response.status_code}") # should be 200 OK

json_data = api_response.json()

print("List of dog pics:")
for url in json_data['message']:
    print(f"\t {url}")