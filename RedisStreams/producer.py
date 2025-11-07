import redis

redis_connection = redis.Redis()

user_data = {"Name" : "eswar", "Age" : 23, "Occupation" : "software Engineer"}

# redis_connection.xadd("example_stream", user_data)


for i in range(1,10):
    data = {"msg_index" : i, "message" : f"Message from index {i}"}
    redis_connection.xadd("example_stream", data)