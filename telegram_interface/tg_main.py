from telethon import TelegramClient, events
import asyncio
from telegram_interface.tg_fast_upload import send_files

def start_bot(config, context_fabirc, video_handler):
    client = TelegramClient(config['bot']['session_name'], config['bot']['api_key'], config['bot']['api_hash'])

    channel = config['bot']['command']['channel']
    hidden_channel = config['bot']['command']['hidden_channel']
    
    @client.on(events.NewMessage(chats=[channel]))
    async def handler(event):
        cmd = event.text.split(' ')
        if cmd[0] == config['bot']['command']['download_command']:
            if(len(cmd) != 2):
                return
            url = cmd[1]
            await client.send_message(channel, config['bot']['messages']['start_handle'])
            
            context = context_fabirc.create_context()
            context.set_video(config,url)
            
            info = video_handler(config,context)
            if info["status"] == "error":
                await client.send_message(channel, config['bot']['messages'][info["error"]])
                return
            
            await send_files(client, channel, hidden_channel, context.frament_paths(config), msg = context.video_context.description)
                
            
    async def main():
        await client.start()
        await client.run_until_disconnected()


    asyncio.run(main())
    

