"""Заготовка сервера OrdersService — допишите методы.

Запуск: uv run python server_starter.py
"""

from concurrent import futures
import sys
from pathlib import Path

import grpc

sys.path.insert(0, str(Path(__file__).parent / "gen"))
import orders_pb2  # noqa: E402
import orders_pb2_grpc  # noqa: E402


class OrdersServicer(orders_pb2_grpc.OrdersServicer):
    def __init__(self):
        self.orders = {}

    def CreateOrder(self, request, context):
        # TODO: проверить id, customer, amount > 0;
        # при ошибке context.abort(grpc.StatusCode.INVALID_ARGUMENT, "...");
        # сохранить заказ в self.orders и вернуть orders_pb2.OrderReply(...).
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "CreateOrder not implemented")

    def ListOrders(self, request, context):
        # TODO: server streaming: yield orders_pb2.OrderReply(...)
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "ListOrders not implemented")
        if False:
            yield orders_pb2.OrderReply()

    def UploadOrders(self, request_iterator, context):
        # TODO: client streaming: прочитать все OrderRequest из request_iterator,
        # посчитать count и total_amount, вернуть orders_pb2.UploadSummary(...).
        context.abort(grpc.StatusCode.UNIMPLEMENTED, "UploadOrders not implemented")


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    orders_pb2_grpc.add_OrdersServicer_to_server(OrdersServicer(), server)
    server.add_insecure_port("127.0.0.1:50052")
    server.start()
    print("orders server on 127.0.0.1:50052", flush=True)
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
