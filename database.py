import aiosqlite
from datetime import datetime

# Создание таблицы состояния игры
async def create_table(db_name='quiz_bot.db'):
    async with aiosqlite.connect(db_name) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS quiz_state (
                user_id INTEGER PRIMARY KEY,
                question_index INTEGER
            );
        ''')
        await db.commit()

# Создание таблицы результатов
async def create_results_table(db_name='quiz_bot.db'):
    async with aiosqlite.connect(db_name) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                score INTEGER DEFAULT 0,
                timestamp TEXT
            );
        ''')
        await db.commit()

# Получение текущего индекса вопроса для пользователя
async def get_quiz_index(user_id, db_name='quiz_bot.db'):
    async with aiosqlite.connect(db_name) as db:
        async with db.execute('SELECT question_index FROM quiz_state WHERE user_id = ?', (user_id,)) as cursor:
            result = await cursor.fetchone()
            return result[0] if result else 0

# Обновление индекса текущего вопроса для пользователя
async def update_quiz_index(user_id, index, db_name='quiz_bot.db'):
    async with aiosqlite.connect(db_name) as db:
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index) VALUES (?, ?)', (user_id, index))
        await db.commit()

# Добавление результата прохождения квиза
async def add_result(user_id, score, db_name='quiz_bot.db'):
    now = datetime.now().isoformat()
    async with aiosqlite.connect(db_name) as db:
        await db.execute('INSERT INTO quiz_results (user_id, score, timestamp) VALUES (?, ?, ?)', (user_id, score, now))
        await db.commit()

# Получение рейтинга игроков
async def get_top_players(limit=10, db_name='quiz_bot.db'):
    async with aiosqlite.connect(db_name) as db:
        async with db.execute('SELECT user_id, MAX(score) AS max_score '
                             'FROM quiz_results GROUP BY user_id ORDER BY max_score DESC LIMIT ?', (limit,)) as cursor:
            rows = await cursor.fetchall()
            return [(row[0], row[1]) for row in rows]