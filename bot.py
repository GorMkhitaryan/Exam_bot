from telegram.ext import Application, CommandHandler, MessageHandler, filters

from Exam_bot.config import BOT_TOKEN
from Exam_bot.database import create_tables

from Exam_bot.handlers.menu import menu
from Exam_bot.handlers.quiz import check_answer
from Exam_bot.handlers.progress import progress
from Exam_bot.handlers.leaderboard import show_leaderboard


def main():

   
    create_tables()

    
    app = Application.builder().token(BOT_TOKEN).build()

   
    app.add_handler(CommandHandler("start", menu))

    
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_answer))

    
    app.add_handler(MessageHandler(filters.Regex("📊 Progress"), progress))

    
    app.add_handler(MessageHandler(filters.Regex("🏆 Leaderboard"), show_leaderboard))

    print("🚀 Bot started...")

    
    app.run_polling()


if __name__ == "__main__":
    main()