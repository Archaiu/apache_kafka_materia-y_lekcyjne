/opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic light --partitions 3 --replication-factor 1
/opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --topic dark --partitions 3 --replication-factor 1
