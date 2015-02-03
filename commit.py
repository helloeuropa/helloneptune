import os
import datetime
import subprocess

YEAR = 2015
LEFT_MARGIN = 5
TOP_MARGIN = 0

ART = [
    "00100100",
    "01111110",
    "11111111",
    "11111111",
    "01111110",
    "00111100",
    "00011000",
]

os.chdir(".")

# 1️⃣ Sunday anchor hesapla
jan1 = datetime.date(YEAR, 1, 1)
start_date = jan1 - datetime.timedelta(days=(jan1.weekday() + 1) % 7)

# 2️⃣ 7x53 boş grid oluştur
grid = [[0 for _ in range(53)] for _ in range(7)]

# 3️⃣ Art'ı grid'e yerleştir
for r in range(len(ART)):
    for c in range(len(ART[0])):
        if ART[r][c] == "1":
            gr = r + TOP_MARGIN
            gc = c + LEFT_MARGIN

            if 0 <= gr < 7 and 0 <= gc < 53:
                grid[gr][gc] = 1

# 4️⃣ Gün gün iterate et
for col in range(53):
    for row in range(7):

        current_date = start_date + datetime.timedelta(days=col * 7 + row)

        if current_date.year == YEAR and grid[row][col] == 1:

            date_str = current_date.strftime("%Y-%m-%dT12:00:00")

            with open("pixel.txt", "a") as f:
                f.write(str(current_date) + "\n")

            subprocess.run(["git", "add", "."], check=True)

            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = date_str
            env["GIT_COMMITTER_DATE"] = date_str

            subprocess.run(
                ["git", "commit", "-m", f"pixel {current_date}"],
                env=env,
                check=True
            )

print("Commitler oluşturuldu.")
