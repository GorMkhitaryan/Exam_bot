from Exam_bot.database import leaderboard

async def show_leaderboard(update, context):

    data = leaderboard()

    text = "🏆 Leaderboard\n\n"

    for i, (name, xp) in enumerate(data, 1):
        text += f"{i}. {name} — {xp} XP\n"

    await update.message.reply_text(text)