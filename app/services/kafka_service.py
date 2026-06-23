import json
from kafka import KafkaProducer


def publicar_evento_pedido(pedido):

    producer = KafkaProducer(
        bootstrap_servers="kafka:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

    evento = {
        "evento": "PEDIDO_CRIADO",
        "pedido_id": pedido["id"],
        "cliente": pedido["cliente"]
    }

    producer.send("pedidos", evento)

    producer.flush()

    producer.close()