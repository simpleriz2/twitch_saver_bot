import subprocess
import os

def _preview(input_video,output_image,logger = None):
    recode_cmd = [
        "ffmpeg",
        "-ss", "5",
        "-i", input_video,
        "-vframes", "1",
        "-vf", "scale=320:-1",
        output_image
    ]
    subprocess.run(recode_cmd, check=True)

            
def create_previews(config,context):
    files = context.frament_paths(config)
    for file in files:
        print("create preview for", file)
        _preview(file[0], file[1], logger = context.logger)