import random
from kafka import KafkaProducer

LIGHT = ["White", "Cream", "Yellow", "Pink", "Sky Blue"]
DARK = ["Black", "Navy", "Dark Red", "Charcoal", "Dark Green"]

producer = KafkaProducer(bootstrap_servers="127.0.0.1:9092")

messages = [("light", random.choice(LIGHT)) for _ in range(50)] + [
    ("dark", random.choice(DARK)) for _ in range(50)
]
random.shuffle(messages)

for i, (topic, color) in enumerate(messages):
    producer.send(topic, key=str(i).encode(), value=color.encode())

producer.flush()
producer.close()
print("Wysłano 100 kolorów.")
