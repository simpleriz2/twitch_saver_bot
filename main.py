
from config.config import get_config, get_auto_config
from context.context_fabric import context_fabric
from video.records.records_handler import handle_video
from video.stream.stream_handler import handle_stream
from telegram_interface.tg_main import bot
from telegram_interface.commands.download_command import download_command
import asyncio

config = get_config()
if config['experimental']['use_auto_config_updating']:
    config = get_auto_config()
fabric = context_fabric()

if __name__ == "__main__":
    _bot = bot(config,fabric)
    _bot.add_command(download_command(config['bot']['command']['download_command'],handle_video,handle_stream))
    asyncio.run(_bot.start())
    input()