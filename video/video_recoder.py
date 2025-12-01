import subprocess

def recode(config,context):
    recode_cmd = [
        "ffmpeg",
        "-i", context.original_path(config),
        "-force_key_frames", "expr:gte(t,n_forced*10)",
        "-c:v", "libx264",
        "-crf", "23",
        "-preset", "veryfast",
        "-c:a", "copy",
        context.recode_path(config)
    ]
    
    subprocess.run(recode_cmd, check=True)