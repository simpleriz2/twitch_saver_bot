import subprocess
from yt_dlp import YoutubeDL
import time
import os
import glob

def load(config,context,frament_handler):
    
    twitch_url = context.url
    frament_duration = config['video']['frament_duration']
    #frament_duration = 10
    with YoutubeDL({"quiet": True}) as ydl:
        info = ydl.extract_info(twitch_url, download=False)
        hls_url = info["url"]

    print("HLS URL:", hls_url)

    ffmpeg_recode = subprocess.Popen([
        "ffmpeg",
        "-i", hls_url,
        "-c:v", "copy",
        "-c:a", "aac",
        "-f", "mpegts",
        "-"
    ], stdout=subprocess.PIPE)

    frament_name = os.path.join(context.path,config['video']['fragment'].replace('$id',"%03d") + ".mp4")
    ffmpeg_segment = subprocess.Popen([
        "ffmpeg",
        "-i", "pipe:0",
        "-c", "copy",
        "-f", "segment",
        "-segment_time", str(frament_duration),
        "-segment_format", "mp4",
        frament_name
    ], stdin=ffmpeg_recode.stdout)

    ffmpeg_recode.stdout.close()

    seen_files = []
    pattern = os.path.join(context.path, config['video']['fragment'].replace('$id','[0-9][0-9][0-9]') + '*')
    while True:
        for file in glob.glob(pattern):
            if file not in seen_files:
                seen_files.append(file)
                print("!!!Новый сегмент готов:", file)
        if not(ffmpeg_segment.poll() is None):
            break
        time.sleep(1)
        
        
