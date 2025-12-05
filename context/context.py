import os
from datetime import datetime


class context:
    path = ""
    url = ""
    def __init__(self,config,logger):
        self.logger = logger
        
        
    def set_video(self,config,url):
        self.url = url
        self._create_folder(config)
        self.logger.path = os.path.join(self.path,config['logger']['log_name'])
        
    def _create_folder(self,config):
        self.path = config['video']['path'] + datetime.now().strftime(("%Y-%m-%d_%H-%M-%S"))
        os.makedirs(self.path)