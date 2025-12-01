from telethon import TelegramClient, events, Button
import asyncio
import random
from config.config import get_config

config = get_config()
# ==== Твои данные ====
api_id = config['bot']['api_key']
api_hash = config['bot']['api_hash']

client = TelegramClient(config['bot']['session_name'], api_id, api_hash)

@client.on(events.NewMessage)
async def handler(event):
    chat = await event.get_chat()

    chat_id = event.chat_id      
    sender_id = event.sender_id  
    text = event.raw_text         

    print(f"\n--- New Message ---")
    print(f"Chat ID: {chat_id}")
    print(f"Sender ID: {sender_id}")
    print(f"Message: {text}")
    
client.start()
client.run_until_disconnected()