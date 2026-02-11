import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import API_TOKEN
from handlers import router
from database import create_table, create_results_table

# Создание экземпляра бота
bot = Bot(token=API_TOKEN)

# Менеджер хранилища (память)
storage = MemoryStorage()

# Диспетчер для обработки входящих сообщений
dp = Dispatcher(storage=storage)

# Подключение роутера обработчиков
dp.include_router(router)

# Основная точка старта приложения
async def main():
      # Создаём необходимые таблицы в базе данных
      await create_table()
      await create_results_table()

      # Начинаем приём сообщений от Телеграм
      await dp.start_polling(bot)

# Запуск главного цикла
if __name__ == '__main__':
      asyncio.run(main())