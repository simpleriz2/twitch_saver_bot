import logging
from context.video_context import video_context
import os
from datetime import datetime
import glob


class context_fabric:
    def create_context(config):
        return request_context(config,None)

class request_context:
    path = ""
    url = ""
    video_context = None
    
    def __init__(self,config,logger):
        self.logger = logger
        
        
    def set_video(self,config,url):
        self.url = url
        try:
            self.video_context = video_context(config,self)
        except:
            return {
                "status": "error",
                "error": "download_error",
            }
        self._create_folder(config)
        
    def _create_folder(self,config):
        self.path = config['video']['path'] + datetime.now().strftime(("%Y-%m-%d_%H-%M-%S"))
        os.makedirs(self.path)
    
    def original_path(self,config):
        return f"{self.path}/{config['video']['original']}.mp4"
    
    def recode_path(self,config):
        if(config['video']['recode_video']):
            return f"{self.path}/{config['video']['recode']}.mp4"
        else:
            return self.original_path(config)
    
    def frament_paths(self,config):
        pattern = os.path.join(self.path, config['video']['fragment'].replace('[id]','[0-9][0-9][0-9]') + '*')
        return glob.glob(pattern)
    
    def clear_temporary_files(self,config):
        os.remove()
        os.remove(f"{self.path}/{config['video']['recode']}.mp4")
    