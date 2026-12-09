import asyncio
import json
import os
from websockets.asyncio.server import serve
from jve.partida import PARTIDA

SALAS = {}  

async def handler(websocket):
    evento_init = json.loads(await websocket.recv())
    sala_id = evento_init["sala"]
    sala = SALAS.setdefault(sala_id, {
        "partida": PARTIDA(N=evento_init.get("N", 6)),
        "conexoes": {},
        "pendente": {},   
    })
    jogador = "X" if not sala["conexoes"] else "O"
    sala["conexoes"][websocket] = jogador

    await websocket.send(json.dumps({
        "type": "init",
        "jogador": jogador,
        "estado": sala["partida"].estado_dict(),
    }))

    try:
        async for msg in websocket:
            evento = json.loads(msg)
            partida = sala["partida"]

            if evento["type"] == "jogada":
                if partida.estado.jogador_atual != (1 if jogador == "X" else -1):
                    await websocket.send(json.dumps({"type": "erro", "msg": "Não é sua vez"}))
                    continue

                indice = evento["indice"]
                seqs = partida.sequencias_possiveis(indice)

                if len(seqs) >= 2:
                    sala["pendente"][jogador] = {"indice": indice, "opcoes": seqs}
                    await websocket.send(json.dumps({
                        "type": "escolher_congelamento",
                        "opcoes": seqs,
                    }))
                else:
                    seq = seqs[0] if len(seqs) == 1 else None
                    partida.jogar(indice, seq)
                    await broadcast(sala, {"type": "estado", "estado": partida.estado_dict()})

            elif evento["type"] == "escolher_congelamento":
                pend = sala["pendente"].pop(jogador, None)
                if pend is None:
                    continue
                partida.jogar(pend["indice"], evento["sequencia"])
                await broadcast(sala, {"type": "estado", "estado": partida.estado_dict()})

    finally:
        sala["conexoes"].pop(websocket, None)

async def broadcast(sala, payload):
    msg = json.dumps(payload)
    for ws in list(sala["conexoes"].keys()):
        try:
            await ws.send(msg)
        except Exception:
            pass

async def main():
    porta = int(os.environ.get("PORT", 8765))
    async with serve(handler, "0.0.0.0", porta):
        print(f"JVE rodando na porta {porta}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
