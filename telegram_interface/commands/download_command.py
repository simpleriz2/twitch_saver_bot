#This command will download and parse twitch.tv records

from telegram_interface.commands.base.command import base_command
from telegram_interface.tg_fast_upload import send_files
from video.video_utils import is_stream

class download_command(base_command):
    def __init__(self,name, video_handler, stream_handler):
        super().__init__(name)
        self.video_handler = video_handler
        self.stream_handler = stream_handler
    async def invoke(self,*args, cmd = None, config = None, bot = None, **kwargs):
        url = cmd[1]
        
        if is_stream(url):
            await self._stream(config,bot, url)
        else:
            await self._record(config,bot, url)
        
        
        
        
    async def _stream(self,config, bot, url):
        channel = config['bot']['command']['channel']
        hidden_channel = config['bot']['command']['hidden_channel']
        
        await bot.client.send_message(channel, config['bot']['messages']['start_handle'])
        
        context = bot.context_fabric.create_stream_context(config)
        context.set_video(config,url)
        
        info = self.stream_handler(config,context)
        
        if info and info["status"] == "error":
            context.logger.error(info["error"])
            context.logger.save()
            return
        
        context.logger.save()
    
    async def _record(self,config, bot, url):
        channel = config['bot']['command']['channel']
        hidden_channel = config['bot']['command']['hidden_channel']
        
        await bot.client.send_message(channel, config['bot']['messages']['start_handle'])
        
        context = bot.context_fabric.create_context(config)
        context.set_video(config,url)
        
        info = self.video_handler(config,context)
        
        if info["status"] == "error":
            await bot.client.send_message(channel, config['bot']['messages'][info["error"]])
            context.logger.error(info["error"])
            context.logger.save()
            return
        
        context.logger.info("start_upload")
        await send_files(bot.client, channel, hidden_channel, context.frament_paths(config), msg = context.video_context.description)
        context.logger.info("end")
        
        context.logger.save()
        