import threading
import time
from kafka import KafkaConsumer

lock = threading.Lock()


def consume(name, group, topics):
    consumer = KafkaConsumer(
        *topics,
        bootstrap_servers="127.0.0.1:9092",
        group_id=group,
        auto_offset_reset="earliest",
        max_poll_records=1,
    )
    for msg in consumer:
        with lock:
            with open("outputs.txt", "a", encoding="utf-8") as f:
                f.write(f"{name} | {msg.topic} (p={msg.partition}) | {msg.value.decode()}\n")
        time.sleep(0.2)


services = (
    [(f"light-{i}", "light-group", ["light"]) for i in range(1, 5)]
    + [(f"dark-{i}", "dark-group", ["dark"]) for i in range(1, 5)]
    + [(f"both-{i}", "both-group", ["light", "dark"]) for i in range(1, 3)]
)

for name, group, topics in services:
    threading.Thread(target=consume, args=(name, group, topics), daemon=True).start()

print("10 serwisów działa. Ctrl+C aby wyjść.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
