import redis

import json

redis_connection = redis.Redis(host="localhost", port=6379,db=1)

redis_connection.set("user:1","Eswar",ex=3)

# user_data = { "Gin Number" : 27942, "Name" : "Eswar Lakkireddy", "Role" : "Software Enginner"}

# redis_connection.set("userdetails:1",json.dumps(user_data))

print(redis_connection.get("user:1"))

# print(json.loads(redis_connection.get("userdetails:1")))
