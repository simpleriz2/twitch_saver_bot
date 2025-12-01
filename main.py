try:
    from config.config import get_config
    from context.context import context_fabric
    from video.video_handler import handle_video
    from telegram_interface.tg_main import start_bot

    config = get_config()
    fabric = context_fabric()

    context = fabric.create_context()

    if __name__ == "__main__":
        while True:
            start_bot(config,fabric,handle_video)
except Exception as e:
    print("Init error:\n", e)
    input()
