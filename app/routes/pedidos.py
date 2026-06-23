import uuid

from fastapi import APIRouter

from app.database import pedidos_collection
from app.schemas import PedidoCreate
from app.services.rabbitmq_service import publicar_pedido_criado
from app.services.kafka_service import publicar_evento_pedido

router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)


@router.post("/")
async def criar_pedido(pedido: PedidoCreate):

    novo_pedido = {
        "id": str(uuid.uuid4()),
        "cliente": pedido.cliente,
        "produto": pedido.produto,
        "quantidade": pedido.quantidade,
        "status": "PENDENTE"
    }

    resultado = await pedidos_collection.insert_one(novo_pedido)

    publicar_pedido_criado(novo_pedido)

    novo_pedido["_id"] = str(resultado.inserted_id)

    return novo_pedido

@router.get("/")
async def listar_pedidos():

    pedidos = []

    async for pedido in pedidos_collection.find():
        pedido["_id"] = str(pedido["_id"])
        pedidos.append(pedido)

  
    return pedidos