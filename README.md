# kafka-spark

A single-node Kafka broker (KRaft, no Zookeeper) and a small Spark cluster (one master, one worker) in Docker, for streaming and batch practice.

## Stack
- Apache Kafka 3.8 (KRaft mode)
- Apache Spark 3.5 (standalone: 1 master, 1 worker with 2 GB / 2 cores)

## Requirements
- Docker Desktop (WSL2 backend)
- Ports 9092, 7077 and 8081 free
- About 3 to 4 GB of RAM

## Run

```bash
git clone git@github.com:Zain-Ahmed-Refaat/kafka-spark.git
cd kafka-spark
make up       # start
make down     # stop
make logs     # follow the logs
make reset    # stop and delete Kafka data
```

## Test Kafka

Create a topic:

```bash
docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic test --bootstrap-server localhost:9092
```

Send messages (type a few lines, then Ctrl+C):

```bash
docker exec -it kafka /opt/kafka/bin/kafka-console-producer.sh --topic test --bootstrap-server localhost:9092
```

Read them back:

```bash
docker exec kafka /opt/kafka/bin/kafka-console-consumer.sh --topic test --from-beginning --bootstrap-server localhost:9092 --max-messages 3
```

## Test Spark

```bash
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  /opt/spark/jobs/hello.py
```

Expected output: `total = 499500`. The Spark UI is at http://localhost:8081.

## Reading Kafka from Spark

Spark needs the Kafka connector package:

```bash
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --conf spark.jars.ivy=/tmp/.ivy \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.3 \
  /opt/spark/jobs/your_job.py
```

## Which Kafka address to use

| Where your code runs | Bootstrap server |
|---|---|
| On your machine (WSL) | `localhost:9092` |
| Inside another container | `kafka:29092` |

## Project layout

```
kafka-spark/
├── jobs/hello.py        # Spark smoke test; put your jobs here
├── docker-compose.yml
└── Makefile
```

## Notes
- Single broker and no replication, so this is for learning, not production.
- The streaming job that connects Kafka to Spark isn't included yet.