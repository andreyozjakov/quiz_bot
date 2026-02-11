from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, KeyboardButton
from aiogram.filters import Command
from quiz import quiz_data, get_question, new_quiz
from database import get_quiz_index, update_quiz_index, add_result, get_top_players
from config import API_TOKEN

router = Router()

# Словарь для учёта счёта пользователей
user_scores = {}

# Обработчик команды "/start"
@router.message(Command(commands=["start"]))
async def start_handler(message: Message):
    from keyboard import ReplyKeyboardBuilder
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="Начать игру"))
    await message.answer("Добро пожаловать в квиз!", reply_markup=builder.as_markup(resize_keyboard=True))

# Обработчик команды "/quiz" и кнопки "Начать игру"
@router.message(F.text == "Начать игру")
@router.message(Command(commands=["quiz"]))
async def quiz_handler(message: Message):
    await message.answer("Давайте начнём квиз!")
    await new_quiz(message)

# Обработчик всех вариантов ответов
@router.callback_query(lambda cq: cq.data.startswith("answer_"))
async def answer_handler(callback: CallbackQuery):
    # Извлекаем индекс текущего вопроса
    current_question_index = await get_quiz_index(callback.from_user.id)
    
    # Извлекаем индекс выбранного варианта
    selected_idx = int(callback.data.split("_")[1])
    
    # Текущие варианты ответов
    options = quiz_data[current_question_index]['options']
    selected_option = options[selected_idx]
    
    # Правильный ответ
    correct_option = quiz_data[current_question_index]['correct_option']
    correct_answer = options[correct_option]
    
    # Проверяем, правильный ли ответ
    if selected_idx == correct_option:
        feedback = f"Ваш ответ: {selected_option}\nВерно!"
        # Добавляем балл за правильный ответ
        user_scores.setdefault(callback.from_user.id, 0)
        user_scores[callback.from_user.id] += 1
    else:
        feedback = f"Ваш ответ: {selected_option}\nНеправильно. Правильный ответ: {correct_answer}"
        
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None
    )
    await callback.message.answer(feedback)
    
    # Обновляем прогресс и идём дальше
    current_question_index += 1
    await update_quiz_index(callback.from_user.id, current_question_index)
    if current_question_index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        await finish_quiz(callback.message, callback.from_user.id)

# Завершение квиза и вывод итогового результата
async def finish_quiz(message, user_id):
    score = user_scores.pop(user_id, 0)  # Получаем счёт и удаляем его
    await add_result(user_id, score)
    top_players = await get_top_players()
    players_list = "\n".join([f"{i + 1}. ID: {player[0]}, Баллы: {player[1]}" for i, player in enumerate(top_players)])
    await message.answer(f"Квиз завершён!\nВаш итоговый счёт: {score}\n\nТоп игроков:\n{players_list}")

# Обработчик всех текстовых сообщений
@router.message()
async def echo_handler(message: Message):
    await message.reply(f"Ваш ответ: {message.text}")