import requests
url = "https://jsonplaceholder.typicode.com/todos"
response = response.get(url)
todos = response.json()

for todo in todos:
    print(todo[title])