# twitch_saver_bot

Twitch Saver Bot is a Telegram bot that automatically downloads videos from Twitch, processes them, and posts them to a Telegram channel.

## Technologies

### Telegram
Telethon

FastTelethonhelper

### Video processing
ffmpeg 

yt_dlp


## Installation
Get your official api_id and api_hash for your Telegram account: Telegram API and put them into config.py.
Install required Python libraries(see reqirements.txt)
Optionally, you can run the bot in a Docker container; everything is ready for this.

## Usage
Run main.py. On the first run, you will complete a short account verification.
After that, your bot will start.
Send a command to the channel (configured in config/config.py), for example:
/download https://www.twitch.tv/123