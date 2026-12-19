# Лекция: gRPC и Protocol Buffers

**«gRPC и Protocol Buffers: контракт, кодогенерация и потоковые вызовы»**  
Python · материалы для практики

## Что в папке

| Путь | Что это |
|---|---|
| `examples/` | Рабочие примеры: `.proto`, сервер и клиент на Python для unary и трёх видов streaming |
| `practice/` | Самостоятельная практика: сервис заказов `OrdersService` и заготовки |
| `examples/smoke_test.py` | Быстрая проверка, что примеры запускаются (поднимает сервер и вызывает `client.py all`) |

## Структура лекции

Идём в своём темпе: блоки можно проходить последовательно, возвращаться к ним и делать паузы, когда удобно.

### Часть 1. Контракт, `.proto`, unary, ошибки

- От локального вызова к RPC; gRPC и его три части: IDL, кодогенерация, рантайм.
- Сравнение gRPC, REST, GraphQL, WebSocket.
- Protocol Buffers: сообщения, типы, номера полей, совместимость, `reserved`.
- Сервис и четыре режима вызовов; кодогенерация `grpc_tools.protoc`.
- Unary-сервер (`Servicer`) и клиент (`Stub`), канал, таймаут.
- **Практика 1:** запустить `examples/server.py` и `client.py unary`.
- Ошибки (`StatusCode`, `context.abort`), дедлайны, отмена, metadata.

### Часть 2. Потоки, практика, ограничения

- Server streaming, client streaming, bidirectional streaming; генераторы как потоки.
- **Практика 2:** `client.py server-stream / client-stream / bidi`, задержка в `CountDown`, ошибка в `client-stream`.
- HTTP/2 и protobuf wire format; TLS, health, reflection, эксплуатация.
- Ограничения gRPC и когда выбирать REST/GraphQL/WebSocket.
- **Практика:** `OrdersService` в `practice/`.
- Итоги, домашнее задание, вопросы.

## Запуск примеров

```bash
cd examples
uv sync --frozen

# терминал 1 — сервер
uv run python server.py

# терминал 2 — клиент
uv run python client.py unary Мир
uv run python client.py unary ""          # ошибка INVALID_ARGUMENT
uv run python client.py server-stream 5
uv run python client.py client-stream 10 20 30
uv run python client.py bidi привет "как дела?"
uv run python client.py all               # все сценарии разом
```

Быстрая проверка всего примера без ручного запуска:

```bash
uv run python smoke_test.py
```

Пересобрать Python-модули после правки `proto/demo.proto`:

```bash
./make_proto.sh
```

### Структура примера

```text
examples/
├── proto/demo.proto        описание сервиса Demo: unary, server stream, client stream, bidi
├── gen/                    сгенерированные demo_pb2.py и demo_pb2_grpc.py (не править руками)
├── server.py               DemoServicer: SayHello, CountDown, Sum, Chat
├── client.py               CLI-клиент: unary | server-stream | client-stream | bidi | all
├── smoke_test.py           автономная проверка запуска
├── make_proto.sh           перегенерация gen/ из proto/
├── pyproject.toml, uv.lock  зависимости: grpcio, grpcio-tools
```

Переменные окружения сервера:

- `GRPC_HOST` — по умолчанию `127.0.0.1`;
- `GRPC_PORT` — по умолчанию `50051`;
- `COUNTDOWN_DELAY` — задержка между сообщениями `CountDown`, по умолчанию `0.1` с (для наглядности потока).

Клиента: `GRPC_ADDR`, по умолчанию `127.0.0.1:50051`.

## Самостоятельная практика

В `practice/` лежит `proto/orders.proto` с сервисом заказов:

- `CreateOrder` — unary;
- `ListOrders` — server streaming;
- `UploadOrders` — client streaming.

Заготовки: `server_starter.py`, `client_starter.py`. Подробное задание и критерии —
[`practice/README.md`](practice/README.md). После попытки разбираем решение вместе на занятии.

```bash
cd practice
uv sync --frozen
uv run python server_starter.py     # терминал 1
uv run python client_starter.py     # терминал 2
```

## Что подготовить к занятию

1. Прогнать `examples/uv run python smoke_test.py` на том компьютере/версии Python, где будете
   показывать (проверено на Python 3.14, `grpcio 1.86.1`).
2. Если в аудитории нет интернета — заранее выполнить `uv sync --frozen` в `examples/` и
   `practice/`, чтобы пакеты были в кеше `uv`, либо взять с собой `.venv`/колёса.
3. Проверить, что порты `50051` и `50052` свободны.
4. Для живой демонстрации удобно заранее держать открытыми два терминала в `examples/`.

## Проверка кода

```bash
cd examples && uv run python smoke_test.py
```
