from context.records.video_context import video_context
import os
from datetime import datetime
import glob
from context.context import context


class stream_context(context):
    path = ""
    url = ""
    video_context = None
    def __init__(self,config,logger):
        self.logger = logger