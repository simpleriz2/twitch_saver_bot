from context.records.video_context import video_context
import os
from datetime import datetime
import glob
from context.context import context

class record_context(context):
    video_context = None
    def __init__(self,config,logger):
        super().__init__(config,logger)
        
        
    def set_video(self,config,url):
        self.url = url
        try:
            self.video_context = video_context(config,self)
        except:
            return {
                "status": "error",
                "error": "download_error",
            }
        super().set_video(config,url)
    
    
    def original_path(self,config):
        return f"{self.path}/{config['video']['original']}.mp4"
    
    def recode_path(self,config):
        if(config['video']['recode_video']):
            return f"{self.path}/{config['video']['recode']}.mp4"
        else:
            return self.original_path(config)
    
    def frament_paths(self,config):
        pattern = os.path.join(self.path, config['video']['fragment'].replace('$id','[0-9][0-9][0-9]') + '.mp4')
        files = glob.glob(pattern)
        files = sorted(files)
        print("Sort:", files)
        fragments = []
        for file in files:
            name, _ = os.path.splitext(file)
            fragments.append([])
            fragments[-1].append(file)
            fragments[-1].append(name+config['video']['preview_postfix']+".jpg")
            if(os.path.exists(fragments[-1][1])):
                fragments[-1].append(True)
            else:
                fragments[-1].append(False)
        return fragments
    
    def clear_temporary_files(self,config):
        os.remove()
        os.remove(f"{self.path}/{config['video']['recode']}.mp4")