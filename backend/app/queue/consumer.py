def consume_events(consumer, handler):
    for message in consumer:
        handler(message.value)
