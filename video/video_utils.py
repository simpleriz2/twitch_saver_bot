import yt_dlp

def is_stream(url):
    ydl_opts = {}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        if info.get("is_live"):
            return True
        return False
    
