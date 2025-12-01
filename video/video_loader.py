import yt_dlp

def download(config,context):
    import yt_dlp

    ydl_opts = {
        "format": "best",
        "hls_segment_threads": 32,       
        "external_downloader": "aria2c",  
        "external_downloader_args": ["-j16", "-x16", "-s16"],
        "merge_output_format": "mp4",   
        "outtmpl": context.original_path(config)  
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([context.url])

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([context.url])
    