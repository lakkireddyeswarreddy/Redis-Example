import redis
from multiprocessing import Process

redis_connection = redis.Redis()

try:
    redis_connection.xgroup_create("example_stream", "group-1")
except redis.exceptions.ResponseError as e:
    if "BUSYGROUP" not in str(e):
        raise


def consumer(consumer_index):
    while True:
        messages = redis_connection.xreadgroup("group-1", f"consumer {consumer_index}", {"example_stream" : ">"}, count=1)
        for stream, event in messages:
            for msg_id, data in event:
                print(f"Consumer {consumer_index} consumed {data}")
                redis_connection.xack("example_stream","group-1",msg_id)

if __name__=="__main__":
    for i in range(3):
        p = Process(target=consumer,args=(i,))
        p.start()