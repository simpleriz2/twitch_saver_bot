import yt_dlp
from string import Template

class video_context:
    name = ""
    description = ""
    def __init__(self,config,context):
        self._init_info(config,context)
        
    def _init_info(self,config,context):
        ydl_opts = {
            'skip_download': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(context.url, download=False)
            video_title = info_dict.get('title', None)
            stream_date = info_dict.get('upload_date', None) 
            stream_category = info_dict.get('categories', ['N/A'])[0] 
            video_duration_seconds = info_dict.get('duration', None)
        self.name = video_title
        
        template = Template(config['bot']['messages']['video_description'])
        self.description = template.safe_substitute(
            name = video_title,
            date = f"{stream_date[0:4]}.{stream_date[4:6]}.{stream_date[6:]}",
            category = stream_category,
            duration = f"{video_duration_seconds//3600}:{video_duration_seconds%3600//60}:{video_duration_seconds%3600%60}")