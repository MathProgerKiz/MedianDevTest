# MedianDevTest

Сервис предоставляет REST API для создания и получения заявок пользователей. Заявки сохраняются в базе данных PostgreSQL, а информация о новых заявках публикуется в Kafka.


Установка и запуск
1. Клонируйте репозиторий
git clone <URL_РЕПОЗИТОРИЯ>
cd <НАЗВАНИЕ_ПАПКИ>

2. Соберите и запустите контейнеры
docker-compose up --build

Эндпоинты API
POST /applications

Создает новую заявку.
curl -X 'POST' \
  'http://127.0.0.1:8000/applications/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "string",
  "user_name": "user",
  "description": "string"
}'

Ответ:
   {
  "description": "string",
  "created_at": "2025-10-08T15:37:00.626676",
  "user_name": "user",
  "name": "string",
  "id": 22
}


GET /applications

Получает список заявок с возможностью фильтрации и пагинации.

curl -X 'GET' \
  'http://127.0.0.1:8000/applications/?size=10&page=1' \
  -H 'accept: application/json'

  Ответ:
    [
  {
    "created_at": "2025-10-08T15:21:22.687712",
    "description": "string",
    "name": "string",
    "id": 1,
    "user_name": "string"
  },
  {
    "created_at": "2025-10-08T15:35:28.730928",
    "description": "string",
    "name": "string",
    "id": 2,
    "user_name": "string"
  },
    .....

curl -X 'GET' \
  'http://127.0.0.1:8000/applications/?size=10&page=1&user_name=user' \
  -H 'accept: application/json'

  Ответ:
   [
  {
    "created_at": "2025-10-08T15:37:00.626676",
    "description": "string",
    "name": "string",
    "id": 22,
    "user_name": "user"
  }
]


Запуск в Docker

Проект использует Docker Compose для развертывания следующих сервисов:

project: FastAPI приложение.

postgres: Контейнер с PostgreSQL.

kafka: Контейнер с Kafka.

Для запуска всех сервисов выполните команду:

docker-compose up --build