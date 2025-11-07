import redis

redis_connection = redis.Redis()

message = "hello from eswar."

redis_connection.publish("messages", message)

notification = "example notification"

redis_connection.publish("notifications", notification)
