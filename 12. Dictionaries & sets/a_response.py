response ={
    "status": "success",
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "age": 20, "active": True},
            {"id": 2, "name": "Bob", "age": 22, "active": False},
            {"id": 3, "name": "Charlie", "age": 21, "active": True}
        ],
        "count": 3
    }
}


for user in response["data"]["users"]:
    if user["active"] == True:
        print(f"{user['name']} is active.")  # Output: Alice is active. Charlie is active.