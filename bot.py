import asyncio
import random
from datetime import datetime
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import pytz

# Токен берётся из переменной окружения.
# НЕ вписывайте токен прямо в код!
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Часовой пояс
YOUR_TIMEZONE = "Europe/Moscow"

# ============ ФУНКЦИИ БОТА ============

async def start_command(update: Update, context):
    user = update.effective_user
    await update.message.reply_text(
        f"👋 Привет, {user.first_name}!\n"
        f"У меня есть 8 функций:\n\n"
        f"1. /start - это сообщение\n"
        f"2. /random - случайное число\n"
        f"3. /time - время и дата\n"
        f"4. /flip - подбросить монетку\n"
        f"5. /calc - калькулятор\n"
        f"6. /joke - случайная шутка\n"
        f"7. /weather - погода в Москве 🌤️\n"
        f"8. /dice - бросить кубик 🎲\n\n"
        f"Выбери команду!"
    )

async def random_command(update: Update, context):
    if len(context.args) == 2:
        try:
            min_val = int(context.args[0])
            max_val = int(context.args[1])
            number = random.randint(min_val, max_val)
            await update.message.reply_text(f"🎲 Число от {min_val} до {max_val}: {number}")
        except:
            await update.message.reply_text("Используй: /random [от] [до]")
    else:
        number = random.randint(1, 100)
        await update.message.reply_text(f"🎲 Случайное число от 1 до 100: {number}")

async def time_command(update: Update, context):
    try:
        tz = pytz.timezone(YOUR_TIMEZONE)
        now = datetime.now(tz)
        days = {
            'Monday': 'Понедельник', 'Tuesday': 'Вторник', 'Wednesday': 'Среда',
            'Thursday': 'Четверг', 'Friday': 'Пятница', 'Saturday': 'Суббота',
            'Sunday': 'Воскресенье'
        }
        day_ru = days.get(now.strftime('%A'), now.strftime('%A'))
        await update.message.reply_text(
            f"📅 **Текущее время ({YOUR_TIMEZONE.split('/')[-1]}):**\n\n"
            f"📆 Дата: {now.strftime('%d.%m.%Y')}\n"
            f"⏰ Время: {now.strftime('%H:%M:%S')}\n"
            f"📋 День недели: {day_ru}"
        )
    except:
        now = datetime.now()
        await update.message.reply_text(
            f"📅 Дата: {now.strftime('%d.%m.%Y')}\n"
            f"⏰ Время (UTC): {now.strftime('%H:%M:%S')}"
        )

async def flip_command(update: Update, context):
    result = random.choice(["Орёл 🦅", "Решка 🪙"])
    await update.message.reply_text(f"🪙 Монетка подброшена: {result}")

async def calc_command(update: Update, context):
    if not context.args:
        await update.message.reply_text("Напиши: /calc [выражение]\nПример: /calc 15+23*2")
        return
    try:
        expression = " ".join(context.args)
        result = eval(expression, {"__builtins__": {}}, {})
        await update.message.reply_text(f"🧮 {expression} = {result}")
    except:
        await update.message.reply_text("❌ Не могу вычислить. Проверь выражение")

async def joke_command(update: Update, context):
    jokes = [
        "Почему программисты путают Хэллоуин и Рождество?\nПотому что Oct 31 == Dec 25!",
        "Как называется утка-программист?\n— Уткодин!",
        "Почему Python не любит природу?\nПотому что у него слишком много змей!",
        "Зачем программист пошел в магазин?\nКупить байты!",
        "Что сказал один массив другому?\n— Я тебя не перевариваю!",
        "Почему бот пошел в школу?\nЧтобы улучшить свой интеллект!"
    ]
    joke = random.choice(jokes)
    await update.message.reply_text(f"😂 Шутка:\n\n{joke}")

async def weather_command(update: Update, context):
    try:
        temperatures = [-5, 0, 3, 7, 12, 18, 22, 15, 8, 2, -3, -10]
        temp = random.choice(temperatures)
        weather_types = ["☀️ Солнечно", "⛅ Облачно", "🌧️ Дождь", "❄️ Снег", "🌤️ Малооблачно", "🌫️ Туман"]
        weather = random.choice(weather_types)
        await update.message.reply_text(
            f"🌤️ **Погода в Москве (пример):**\n\n"
            f"🌡️ Температура: {temp}°C\n"
            f"☁️ Состояние: {weather}\n"
            f"💨 Ветер: {random.randint(1, 10)} м/с\n"
            f"💧 Влажность: {random.randint(30, 90)}%\n\n"
            f"🔗 Для реальных данных получите API ключ на openweathermap.org"
        )
    except Exception as e:
        await update.message.reply_text(f"❌ Ошибка погоды: {str(e)[:50]}")

async def dice_command(update: Update, context):
    try:
        dice_type = "D6"
        if context.args:
            arg = context.args[0].upper()
            if arg in ["D4", "D6", "D8", "D10", "D12", "D20", "D100"]:
                dice_type = arg
            else:
                await update.message.reply_text(
                    "Доступные кубики: D4, D6, D8, D10, D12, D20, D100\n"
                    "Пример: /dice D20"
                )
                return
        sides = int(dice_type[1:])
        result = random.randint(1, sides)
        if result == 1:
            emoji = "😟"
        elif result == sides:
            emoji = "🎉"
        elif result > sides * 0.8:
            emoji = "😊"
        elif result < sides * 0.3:
            emoji = "😐"
        else:
            emoji = "🎲"
        await update.message.reply_text(
            f"{emoji} **Бросок {dice_type}:**\n\n"
            f"🎲 **Результат: {result}**\n"
            f"📊 От 1 до {sides}"
        )
    except Exception as e:
        await update.message.reply_text(f"❌ Ошибка кубика: {e}")

async def handle_message(update: Update, context):
    text = update.message.text.lower()
    user = update.effective_user
    if text in ['привет', 'hello', 'hi']:
        await update.message.reply_text(f"👋 Привет, {user.first_name}!")
    elif 'время' in text:
        await time_command(update, context)
    elif 'погода' in text:
        await weather_command(update, context)
    elif 'кубик' in text or 'кости' in text:
        await dice_command(update, context)
    elif 'как дела' in text:
        await update.message.reply_text("У меня всё отлично! А у тебя?")
    elif 'команды' in text or 'функции' in text:
        await start_command(update, context)
    elif 'спасибо' in text:
        await update.message.reply_text("Всегда пожалуйста! 😊")
    else:
        await update.message.reply_text(
            "Я понимаю 8 команд:\n"
            "/start /random /time /flip /calc /joke /weather /dice\n\n"
            "Или скажи 'привет', 'погода' или 'кубик' 😉"
        )

# ============ ЗАПУСК ============

if __name__ == "__main__":
    if not TOKEN:
        print("❌ Ошибка: переменная окружения TELEGRAM_BOT_TOKEN не задана!")
        print("Задайте её перед запуском, например:")
        print("  export TELEGRAM_BOT_TOKEN='ваш_токен'  (Linux/Mac)")
        print("  set TELEGRAM_BOT_TOKEN=ваш_токен       (Windows)")
        exit(1)

    print("🤖 Бот запущен!")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("random", random_command))
    app.add_handler(CommandHandler("time", time_command))
    app.add_handler(CommandHandler("flip", flip_command))
    app.add_handler(CommandHandler("calc", calc_command))
    app.add_handler(CommandHandler("joke", joke_command))
    app.add_handler(CommandHandler("weather", weather_command))
    app.add_handler(CommandHandler("dice", dice_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()
