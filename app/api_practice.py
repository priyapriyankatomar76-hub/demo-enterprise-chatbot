import requests

url = "https://jsonplaceholder.typicode.com/todos"
response = requests.get(url)
todos = response.json()

for todo in todos[:9]:
    print(todo["title"])