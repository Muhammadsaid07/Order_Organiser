import asyncio
import logging
import sys
import os

from aiogram import Bot, Dispatcher
from aiogram.utils.token import TokenValidationError
from aiohttp import web

from bot.config import BOT_TOKEN, ADMIN_ID, is_token_valid
from bot.handlers import user, admin

# Logging setup
logging.basicConfig(level=logging.INFO, stream=sys.stdout)
logger = logging.getLogger(__name__)

async def handle_health(request):
    return web.Response(text=f"🚀 Bot is running!\n\nAdmin ID: {ADMIN_ID}\nStatus: Active", content_type='text/plain')

async def start_web_server():
    app = web.Application()
    app.router.add_get('/', handle_health)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', 3000)
    await site.start()
    logger.info("🌐 Web server started on port 3000")

async def start_bot():
    if not is_token_valid():
        logger.error("❌ BOT_TOKEN is missing or invalid! Please update your .env file with a real token from @BotFather.")
        return

    # Initialize Bot and Dispatcher
    try:
        bot = Bot(token=BOT_TOKEN)
        dp = Dispatcher()

        # Register routers
        dp.include_router(user.router)
        dp.include_router(admin.router)

        logger.info(f"🚀 Bot is starting with ADMIN_ID: {ADMIN_ID}")
        if ADMIN_ID == 0:
            logger.warning("⚠️ ADMIN_ID is set to 0. You will not receive any order notifications!")
        
        # Start web server for AI Studio preview
        await start_web_server()
        
        await dp.start_polling(bot)
    except TokenValidationError:
        logger.error("❌ Token is invalid! Please check your BOT_TOKEN in .env.")
    except Exception as e:
        logger.error(f"❌ An error occurred: {e}")

async def main():
    # Run Bot
    await start_bot()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Bot stopped.")
