# from kafka import KafkaProducer,KafkaConsumer
# import json
#
#
# def get_producer_config():
#         producer = KafkaProducer(bootstrap_servers=['localhost:9092'],
#                              value_serializer=lambda x:
#                              json.dumps(x).encode('utf-8'))
#     print(producer.config)
#     # return producer