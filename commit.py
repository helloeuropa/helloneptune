import os
import datetime
import subprocess

repo_path = "."
start_date = datetime.date(2015, 1, 1)

# 7x52 basit bir kalp şekli örneği
pixel_art = [
    "00100100",
    "01111110",
    "11111111",
    "11111111",
    "01111110",
    "00111100",
    "00011000",
]

os.chdir(repo_path)

day_offset = 0

for week in range(52):
    for day in range(7):
        if week < len(pixel_art[0]) and day < len(pixel_art):
            if pixel_art[day][week % len(pixel_art[0])] == "1":
                commit_date = start_date + datetime.timedelta(days=day_offset)

                date_str = commit_date.strftime("%Y-%m-%dT12:00:00")

                with open("pixel.txt", "a") as f:
                    f.write(str(commit_date) + "\n")

                subprocess.run(["git", "add", "."])

                env = os.environ.copy()
                env["GIT_AUTHOR_DATE"] = date_str
                env["GIT_COMMITTER_DATE"] = date_str

                subprocess.run(["git", "commit", "-m", f"pixel {commit_date}"], env=env)

        day_offset += 1
