
import subprocess
from multiprocessing import Pool
import os

def parse_video(file_path, output_pattern, fragment_duration, logger = None, use_gpu=False):
    split_cmd = ["ffmpeg"]

    if use_gpu:
        split_cmd += ["-hwaccel", "cuda"]

    split_cmd += [
        "-i", file_path,
        "-c", "copy",           
        "-map", "0",
        "-f", "segment",
        "-segment_time", str(fragment_duration),
        "-reset_timestamps", "1",
        output_pattern
    ]

    if not(logger):
        subprocess.run(split_cmd, check=True)
    else:    
        with subprocess.Popen(split_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as proc:
            for line in proc.stdout:
                logger.info(line.strip())

            return_code = proc.wait()
            if return_code != 0:
                raise subprocess.CalledProcessError(return_code, split_cmd)
        

def parse_videos(video_list, output_dir, fragment_name,duration, logger = None, workers=4, use_gpu=False):
    tasks = []
    for video_path in video_list:
        output_pattern = os.path.join(output_dir, fragment_name)
        tasks.append((video_path, output_pattern, duration, logger, use_gpu))

    with Pool(workers) as pool:
        pool.starmap(parse_video, tasks)
        
def parse(config,context):
    frament_name = config['video']['fragment'].replace('$id',"%03d") + ".mp4"
    parse_videos([context.recode_path(config)],context.path,frament_name,config['video']['frament_duration'], use_gpu=config['experimental']['use_gpu'])