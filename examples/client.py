"""Клиент gRPC-демо на Python.

Примеры:
  uv run python client.py unary Мир
  uv run python client.py unary ""
  uv run python client.py server-stream 5
  uv run python client.py client-stream 10 20 30
  uv run python client.py bidi привет "как дела?"
  uv run python client.py all
"""

import argparse
import os
import sys
from pathlib import Path

import grpc

sys.path.insert(0, str(Path(__file__).parent / "gen"))
import demo_pb2  # noqa: E402
import demo_pb2_grpc  # noqa: E402

ADDR = os.environ.get("GRPC_ADDR", "127.0.0.1:50051")


def open_stub():
    channel = grpc.insecure_channel(ADDR)
    return channel, demo_pb2_grpc.DemoStub(channel)


def call_unary(stub, name):
    try:
        reply = stub.SayHello(demo_pb2.HelloRequest(name=name), timeout=3.0)
        print(reply.message)
    except grpc.RpcError as e:
        print(f"RPC failed: {e.code()} — {e.details()}")


def call_server_stream(stub, start):
    try:
        for reply in stub.CountDown(demo_pb2.CountDownRequest(start=start), timeout=5.0):
            print(reply.value, flush=True)
    except grpc.RpcError as e:
        print(f"RPC failed: {e.code()} — {e.details()}")


def call_client_stream(stub, values):
    def numbers():
        for value in values:
            yield demo_pb2.Number(value=value)

    try:
        reply = stub.Sum(numbers(), timeout=5.0)
        print(f"count={reply.count} total={reply.total}")
    except grpc.RpcError as e:
        print(f"RPC failed: {e.code()} — {e.details()}")


def call_bidi(stub, messages):
    def outgoing():
        for text in messages:
            yield demo_pb2.ChatMessage(author="client", text=text)

    try:
        for reply in stub.Chat(outgoing(), timeout=5.0):
            print(f"{reply.author}: {reply.text}", flush=True)
    except grpc.RpcError as e:
        print(f"RPC failed: {e.code()} — {e.details()}")


def main():
    parser = argparse.ArgumentParser(description="gRPC demo client")
    parser.add_argument(
        "mode",
        choices=["unary", "server-stream", "client-stream", "bidi", "all"],
        help="сценарий вызова",
    )
    parser.add_argument("args", nargs="*", help="аргументы сценария")
    ns = parser.parse_args()

    channel, stub = open_stub()
    try:
        if ns.mode == "unary":
            call_unary(stub, " ".join(ns.args) if ns.args else "Мир")
        elif ns.mode == "server-stream":
            call_server_stream(stub, int(ns.args[0]) if ns.args else 5)
        elif ns.mode == "client-stream":
            vals = [int(x) for x in ns.args] if ns.args else [1, 2, 3]
            call_client_stream(stub, vals)
        elif ns.mode == "bidi":
            call_bidi(stub, ns.args or ["привет", "как дела?"])
        elif ns.mode == "all":
            print("== unary")
            call_unary(stub, "Мир")
            print("== server-stream")
            call_server_stream(stub, 3)
            print("== client-stream")
            call_client_stream(stub, [10, 20, 30])
            print("== bidi")
            call_bidi(stub, ["привет", "как дела?"])
            print("== error (empty name)")
            call_unary(stub, "")
    finally:
        channel.close()


if __name__ == "__main__":
    main()
