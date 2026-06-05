from Exam_bot.quiz_engine import load_question
from Exam_bot.database import add_xp, update_level


async def send_question(update, context):

    subject = context.user_data.get("subject")
    difficulty = context.user_data.get("difficulty")

    if not subject or not difficulty:
        await update.message.reply_text("Select subject first")
        return

    q = load_question(subject, difficulty)

    context.user_data["correct"] = q["answer"]

    await update.message.reply_text(
        f"{q['question']}\n\n"
        f"A) {q['options'][0]}\n"
        f"B) {q['options'][1]}\n"
        f"C) {q['options'][2]}\n"
        f"D) {q['options'][3]}"
    )


async def check_answer(update, context):

    user_answer = update.message.text
    correct = context.user_data.get("correct")

    user_id = update.effective_user.id

    if user_answer == correct:

        add_xp(user_id, 10)
        update_level(user_id)

        await update.message.reply_text("✅ Correct +10 XP")

    else:
        await update.message.reply_text(f"❌ Wrong. Answer: {correct}")

    await send_question(update, context)