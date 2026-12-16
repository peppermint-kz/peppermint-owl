import argparse
import asyncio
import sys

from scenarios.api_user.create_handler import ApiUserCreateHandler


async def main():
    parser = argparse.ArgumentParser(description="Создание нового API пользователя и генерация токенов")
    parser.add_argument("--name", required=True, help="Имя владельца API ключа (например, 'Mobile App')")
    parser.add_argument("--email", required=True,
                        help="Уникальный email для идентификации (например, 'api@mycompany.com')")

    args = parser.parse_args()

    handler = ApiUserCreateHandler()

    try:
        result = await handler.handle(name=args.name, email=args.email)
        print(f"Access Token: {result.access_token}")
    except Exception as e:
        print(e, file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(main())
