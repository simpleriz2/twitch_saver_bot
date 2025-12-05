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
        
    if context.logger:
        def progress_hook(d):
            if d.get("status") == "downloading":
                context.logger.info(f"Downloading: {d.get('filename')} {d.get('_percent_str')}")
            elif d.get("status") == "finished":
                context.logger.info(f"Finished downloading: {d.get('filename')}")
                
        ydl_opts["logger"] = context.logger
        ydl_opts["progress_hooks"] = [progress_hook]
        
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([context.url])
    