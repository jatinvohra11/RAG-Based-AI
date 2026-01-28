# Converts the video to mp3
import os
import subprocess

files = os.listdir("Videos")

for file in files:
    print(file)

    name = file.replace(".avi", "")
    parts = name.split("_")

    # g02_c01
    tutorial_number = parts[2] + "_" + parts[3]

    # ApplyEyeMakeup
    file_name = parts[1]

    print(tutorial_number, file_name)

    subprocess.run([
        "ffmpeg",
        "-i", f"Videos/{file}",
        f"audios/{tutorial_number}_{file_name}.mp3"
    ])
