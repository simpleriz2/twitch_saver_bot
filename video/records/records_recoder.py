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
    
    if not(context.logger):
        subprocess.run(recode_cmd, check=True)
    else:    
        with subprocess.Popen(recode_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as proc:
            for line in proc.stdout:
                context.logger.info(line.strip())

            return_code = proc.wait()
            if return_code != 0:
                raise subprocess.CalledProcessError(return_code, recode_cmd)