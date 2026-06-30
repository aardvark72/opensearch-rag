import json

def publish_document_event(producer, topic: str, payload: dict) -> None:
    producer.send(topic, value=json.dumps(payload).encode("utf-8"))
    producer.flush()
