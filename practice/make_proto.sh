#!/usr/bin/env bash
# Перегенерировать Python-модули из proto/orders.proto в каталог gen/.
set -euo pipefail
cd "$(dirname "$0")"
uv run --quiet python -m grpc_tools.protoc \
  -I proto \
  --python_out=gen \
  --grpc_python_out=gen \
  proto/orders.proto
echo "Сгенерировано в gen/: orders_pb2.py, orders_pb2_grpc.py"
