from video.stream.stream_loader import load
import traceback


def handle_stream(config,context, fragment_handler = None):
    load(config, context, fragment_handler)