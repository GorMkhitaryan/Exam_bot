from Exam_bot.database import get_user

async def progress(update, context):

    user_id = update.effective_user.id
    data = get_user(user_id)

    if not data:
        await update.message.reply_text("No data")
        return

    xp, level, username = data

    await update.message.reply_text(
        f"""📊 Profile

👤 {username}
⭐ XP: {xp}
📈 Level: {level}
"""
    )