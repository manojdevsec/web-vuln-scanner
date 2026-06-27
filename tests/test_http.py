from network.client import HttpClient

client = HttpClient()

response = client.get(
    "https://example.com"
)

print(response.status_code)