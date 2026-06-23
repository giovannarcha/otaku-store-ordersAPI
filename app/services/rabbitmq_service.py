import json
import pika


def publicar_pedido_criado(pedido):

    print("PUBLICANDO NO RABBITMQ")

    try:

        connection = pika.BlockingConnection(
            pika.ConnectionParameters("rabbitmq")
        )

        channel = connection.channel()

        channel.queue_declare(queue="pedido_criado")

        print("FILA CRIADA")

        mensagem = {
            "pedido_id": pedido["id"],
            "cliente": pedido["cliente"]
        }

        channel.basic_publish(
            exchange="",
            routing_key="pedido_criado",
            body=json.dumps(mensagem)
        )

        print("MENSAGEM ENVIADA")

        connection.close()

    except Exception as e:
        print("ERRO RABBITMQ:", e)