import requests




database={
    1:"alice",
    2:"bob",
    3:"kiran"
}

def get_user_from_db(user_id):
    return database.get(user_id)

def get_users():
    res=requests.get("https://jsonplaceholder.typicode.com/users")
    if res.status_code==200:
        return res.json()

    raise requests.HTTPError