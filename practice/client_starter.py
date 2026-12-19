"""Заготовка клиента OrdersService — допишите вызовы.

Запуск: uv run python client_starter.py
"""

import sys
from pathlib import Path

import grpc

sys.path.insert(0, str(Path(__file__).parent / "gen"))
import orders_pb2  # noqa: E402
import orders_pb2_grpc  # noqa: E402


def run():
    with grpc.insecure_channel("127.0.0.1:50052") as channel:
        stub = orders_pb2_grpc.OrdersStub(channel)

        # TODO 1: вызвать CreateOrder для заказа o-1 (alice, 100) и напечатать ответ.
        # TODO 2: вызвать CreateOrder для заказа o-2 (bob, 50).
        # TODO 3: ListOrders для customer="alice" — напечатать полученные заказы.
        # TODO 4: UploadOrders — передать генератор из трёх заказов, напечатать summary.
        # TODO 5: вызвать CreateOrder с пустым id и напечатать код ошибки.
        print("TODO: implement client calls")


if __name__ == "__main__":
    run()
