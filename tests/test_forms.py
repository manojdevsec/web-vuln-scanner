import requests
from crawler.form_parser import FormParser

url = "https://www.jainuniversity.ac.in/enquiry"

response = requests.get(url)

forms = FormParser.extract(
    response.text
)

print(forms)