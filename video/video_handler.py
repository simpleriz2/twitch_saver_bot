from video.video_loader import download
from video.video_recoder import recode
from video.video_parser import parse



def handle_video(config,context):
    try:
        download(config,context)
    except:
        return {
            "status": "error",
            "error": "download_error",
        }
    try:
        if(config['video']['recode_video']):
            recode(config,context)
        parse(config,context)
    except Exception as e:
        print(e)
        return {
            "status": "error",
            "error": "parse_error",
        }
    return {
        "status": "complite",
        }
        
    
