from abc import ABC, abstractmethod

class base_command(ABC):
    def __init__(self,name): 
        self.name = name if name.startswith("/") else "/" + name
    
    def check_syntax(self,syntax):
        return (self.name == syntax[0])
    
    @abstractmethod
    async def invoke(self, *args, **kwargs):
        pass
    
    
class command(base_command):
    def __init__(self,name,handler):
        
        super().__init__(name)
        
        if callable(handler):
            self.handler = handler
        else:
            raise ValueError("handler is not correct")
        
    async def invoke(self, *args, **kwargs):
        self.handler(*args, **kwargs)

    