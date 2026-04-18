import requests

# api_data = {
#     "email": "salimjj@gmail.com",
#     "password": "123456",
# }
#
# url = "http://10.197.64.219:5000/api/v1/add_admin"
# headers = {
#     "Content-Type": "application/json"
# }
#
# res = requests.post(url, json=api_data, headers=headers)
# print(res.json())
#
api_data = {
    "email": "salimjj@gmail.com",
    "password": "123456",
}

url = "http://10.197.64.219:5000/api/v1/login"
headers = {
    "Content-Type": "application/json"
}

res = requests.post(url, json=api_data, headers=headers)
print(res.json())