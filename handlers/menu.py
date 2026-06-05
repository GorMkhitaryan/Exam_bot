from Exam_bot.handlers.quiz import check_answer
async def menu(update, context):

    text = update.message.text

    if text == "📚 Learn":
        await update.message.reply_text("Coming soon...")

    elif text == "📝 Quiz":
        await update.message.reply_text(
            "Choose subject:\n"
            "➗ math\n"
            "🌍 geography"
        )

    elif text in ["math", "geography"]:
        context.user_data["subject"] = text
        await update.message.reply_text("Choose difficulty: easy / medium / hard")

    elif text in ["easy", "medium", "hard"]:
        context.user_data["difficulty"] = text

        from Exam_bot.handlers.quiz import send_question
        await send_question(update, context)

    if "correct" in context.user_data:
        return await check_answer(update, context)