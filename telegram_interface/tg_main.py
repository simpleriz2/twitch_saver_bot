from telethon import TelegramClient, events
import asyncio
from telegram_interface.tg_fast_upload import send_files        
    
class bot:
    commands = []
    def __init__(self,config,context_fabric = None):
        self.context_fabric = context_fabric
        self.client = TelegramClient(config['bot']['session_name'], config['secrets']['api_key'], config['secrets']['api_hash'])
        self.channel = config['bot']['command']['channel']
        self.hidden_channel = config['bot']['command']['hidden_channel']

        @self.client.on(events.NewMessage)
        async def handler(event):
            cmd = event.text.split(' ')
            for command in self.commands:
                if command.check_syntax(cmd):
                   await command.invoke(event = event,config = config,cmd = cmd,bot = self)
                   return 
    
    async def start(self):
        await self.client.start()
        await self.client.run_until_disconnected()
        
    def add_command(self,command):
        self.commands.append(command)

