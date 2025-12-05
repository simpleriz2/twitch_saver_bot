from string import Template
from datetime import datetime


class logger:
    msg_list = []
    path = None
    def __init__(self,config):
        self.log_template = Template(config['logger']['log_template'])
    
    def _log(self,message, level = "INFO"):
        self.msg_list.append(
            self.log_template.safe_substitute(
                level = level,
                time = datetime.now().strftime(("%Y-%m-%d_%H-%M-%S")),
                message = message)
        )
        
    def info(self, msg):
        self._log(msg, level = "INFO")

    def warning(self, msg):
        self._log(msg, level = "WARNING")

    def error(self, msg):
        self._log(msg, level = "ERROR")

    def debug(self, msg):
        self._log(msg, level = "DEBUG")
    
    
    def save(self):
        if self.path:
            with open(self.path,'w') as f:
                f.write("\n".join(self.msg_list))
    
    def __del__(self):
        self.save()
            