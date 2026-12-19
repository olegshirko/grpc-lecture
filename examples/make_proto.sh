#!/usr/bin/env bash
# Перегенерировать Python-модули из proto/demo.proto в каталог gen/.
set -euo pipefail
cd "$(dirname "$0")"
uv run --quiet python -m grpc_tools.protoc \
  -I proto \
  --python_out=gen \
  --grpc_python_out=gen \
  proto/demo.proto
echo "Сгенерировано в gen/: demo_pb2.py, demo_pb2_grpc.py"
