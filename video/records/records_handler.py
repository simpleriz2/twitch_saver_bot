from video.records.records_loader import download
from video.records.records_recoder import recode
from video.records.records_parser import parse
from video.records.records_preview import create_previews
import traceback


def handle_video(config,context):
    try:
        download(config,context)
    except Exception as e:
        error_type = type(e).__name__     
        error_msg = str(e)                
        tb_str = traceback.format_exc()   
        
        context.logger.error(f"{error_type}: {error_msg}\т{tb_str}")
        return {
            "status": "error",
            "error": "download_error",
        }
    try:
        if(config['video']['recode_video']):
            recode(config,context)
        parse(config,context)
        print("parse complite")
        create_previews(config,context)
    except Exception as e:
        error_type = type(e).__name__     
        error_msg = str(e)                
        tb_str = traceback.format_exc()   
        
        context.logger.error(f"{error_type}: {error_msg}\т{tb_str}")
        return {
            "status": "error",
            "error": "parse_error:",
        }
    return {
        "status": "complite",
        }
        
    
