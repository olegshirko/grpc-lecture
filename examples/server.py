"""Сервер gRPC-демо на Python: unary + три режима streaming.

Запуск:  uv run python server.py
Адрес:   127.0.0.1:50051
"""

from concurrent import futures
import os
import signal
import sys
import time
from pathlib import Path

import grpc

sys.path.insert(0, str(Path(__file__).parent / "gen"))
import demo_pb2  # noqa: E402
import demo_pb2_grpc  # noqa: E402

HOST = os.environ.get("GRPC_HOST", "127.0.0.1")
PORT = int(os.environ.get("GRPC_PORT", "50051"))
COUNTDOWN_DELAY = float(os.environ.get("COUNTDOWN_DELAY", "0.1"))


class DemoServicer(demo_pb2_grpc.DemoServicer):
    def SayHello(self, request, context):
        if not request.name.strip():
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "name is required")
        return demo_pb2.HelloReply(message=f"Привет, {request.name}!")

    def CountDown(self, request, context):
        if request.start < 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "start must be >= 0")
        for value in range(request.start, 0, -1):
            if not context.is_active():
                return
            yield demo_pb2.CountReply(value=value)
            time.sleep(COUNTDOWN_DELAY)

    def Sum(self, request_iterator, context):
        total = 0
        count = 0
        for number in request_iterator:
            if number.value < 0:
                context.abort(grpc.StatusCode.INVALID_ARGUMENT, "negative numbers are not allowed")
            total += number.value
            count += 1
        return demo_pb2.SumReply(total=total, count=count)

    def Chat(self, request_iterator, context):
        for msg in request_iterator:
            if not msg.text.strip():
                context.abort(grpc.StatusCode.INVALID_ARGUMENT, "text must not be empty")
            yield demo_pb2.ChatMessage(author="server", text=f"echo: {msg.text}")


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    demo_pb2_grpc.add_DemoServicer_to_server(DemoServicer(), server)
    server.add_insecure_port(f"{HOST}:{PORT}")
    server.start()
    print(f"server on {HOST}:{PORT}", flush=True)

    def stop(*_args):
        print("stopping...", flush=True)
        server.stop(grace=1)

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
