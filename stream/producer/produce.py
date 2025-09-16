from kafka import KafkaProducer
import json

def kafka_python_producer_sync(producer, msg, topic):
    producer.send(topic, bytes(msg, encoding='utf-8'))
    print("Sending " + msg)
    producer.flush(timeout=60)


def success(metadata):
    print(metadata.topic)


def error(exception):
    print(exception)


def kafka_python_producer_async(producer, msg, topic):
    producer.send(topic, bytes(msg, encoding='utf-8')).add_callback(success).add_errback(error)
    producer.flush()


def produce_from_file(producer, file):
    f = open(file)
    data = json.load(f)
    for item in data:
        kafka_python_producer_sync(producer, msg=json.dumps(item), topic='trackerpoint')
    f.close()


if __name__ == '__main__':
    producer = KafkaProducer(bootstrap_servers='35.223.44.188:9092')  # use your VM's external IP Here!
    produce_from_file(producer, '../data/trackerpoints.json')
