import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        print("====================")
        print(   "API Information  ")
        print("====================")

        print("status:success")
        print("Name:",data["name"])
        print("username:",data["username"])
        print("email:",data["email"])
        print("phone:",data["phone"])
        print("city:",data["address"]["city"])
        print("wensite:",data["website"])

        print("=====================")

    else:
        print("API request failed!")   
        print("status code:",response.status_code) 

except requests.exceptions.RequestException:
    print("API request failed due to a connection error!")

