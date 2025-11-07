from multiprocessing import Process
import redis

redis_connection=redis.Redis()

def subscribe_messages_channel(subscriber_index):
    
    subscriber = redis_connection.pubsub()
    
    subscriber.subscribe("messages")
    
    if subscriber_index == 2:
        subscriber.subscribe("notifications")
    
    for message in subscriber.listen():
        if message.get("type") == "message":
            print(message)

if __name__ == "__main__":
    
    for i in range(3):
        p = Process(target=subscribe_messages_channel, args=(i,))
        p.start()


