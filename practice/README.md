# Практика: сервис заказов OrdersService

Цель: самостоятельно описать/дополнить сервер и клиент для сервиса заказов с тремя режимами
gRPC. Файл `proto/orders.proto` уже готов, Python-модули сгенерированы в `gen/` командой
`make_proto.sh`.

## Подготовка

```bash
uv sync --frozen
uv run python server_starter.py     # в первом терминале
uv run python client_starter.py     # во втором
```

## Задания

1. **`CreateOrder` (unary).** Проверить:
   - `id` — непустая строка (без учёта одних пробелов);
   - `customer` — непустая строка;
   - `amount > 0`.
   Иначе `context.abort(grpc.StatusCode.INVALID_ARGUMENT, "...")`. Сохранить заказ в памяти
   сервера и вернуть `OrderReply` со `status="created"`.

2. **`ListOrders` (server streaming).** Вернуть поток `OrderReply`:
   - если `customer` пустой — все заказы;
   - иначе только заказы этого клиента.
   Используйте `yield`.

3. **`UploadOrders` (client streaming).** Прочитать `request_iterator`, проверить каждый
   заказ (как в `CreateOrder`), посчитать `count` и `total_amount`, вернуть `UploadSummary`.
   При ошибке одного из заказов — `INVALID_ARGUMENT`.

4. **Клиент `client_starter.py`.** Вызвать:
   - `CreateOrder` для `o-1` (`alice`, 100) и `o-2` (`bob`, 50);
   - `ListOrders` для `alice` и напечатать результат;
   - `UploadOrders`, передав генератор из трёх заказов, напечатать `count` и `total_amount`;
   - `CreateOrder` с пустым `id` и поймать `grpc.RpcError`, напечатав `e.code()` и `e.details()`.

5. **Дополнительно.** Добавьте в `CreateOrder` проверку дубликата `id` и возвращайте
   `ALREADY_EXISTS`; добавьте в клиент `timeout=1.0` и метаданные `x-request-id`.

## Что должно получиться

После выполнения вызовов клиент напечатает примерно так:

```text
created: o-1 alice 100 created
created: o-2 bob 50 created
list alice:
  o-1 alice 100 created
upload: 3 60
error: StatusCode.INVALID_ARGUMENT id is required
```

Решение разбираем вместе на занятии.
