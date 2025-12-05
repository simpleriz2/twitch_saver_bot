from context.logger import logger
from context.records.records_context import record_context
from context.stream.stream_context import stream_context


class context_fabric:
    def create_context(self,config):
        return record_context(config,logger(config))
    
    def create_stream_context(self,config):
        return stream_context(config,logger(config))
    