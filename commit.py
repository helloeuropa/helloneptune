import os
import datetime
import subprocess
import argparse

# ----------------------------
# 🎨 ART DEFINITIONS
# ----------------------------

ARTS = {
    "heart": [
        "00100100",
        "01111110",
        "11111111",
        "11111111",
        "01111110",
        "00111100",
        "00011000",
    ],
    "monster": [
        "00111100",
        "01111110",
        "11111111",
        "11011011",
        "11111111",
        "01100110",
        "11000011",
    ],
}

# ----------------------------
# 🔧 CLI ARGUMENTS
# ----------------------------

parser = argparse.ArgumentParser()
parser.add_argument("--type", default="heart", choices=ARTS.keys())
parser.add_argument("--year", type=int, default=2015)
parser.add_argument("--left", type=int, default=5)
parser.add_argument("--top", type=int, default=0)
parser.add_argument("--intensity", type=int, default=1)

args = parser.parse_args()

ART = ARTS[args.type]
YEAR = args.year
LEFT_MARGIN = args.left
TOP_MARGIN = args.top
INTENSITY = args.intensity

# ----------------------------
# 📅 Sunday Anchor
# ----------------------------

jan1 = datetime.date(YEAR, 1, 1)
start_date = jan1 - datetime.timedelta(days=(jan1.weekday() + 1) % 7)

grid = [[0 for _ in range(53)] for _ in range(7)]

# ----------------------------
# 🧱 Place Art
# ----------------------------

for r in range(len(ART)):
    for c in range(len(ART[0])):
        if ART[r][c] == "1":
            gr = r + TOP_MARGIN
            gc = c + LEFT_MARGIN

            if 0 <= gr < 7 and 0 <= gc < 53:
                grid[gr][gc] = 1

# ----------------------------
# 🚀 Generate Commits
# ----------------------------

for col in range(53):
    for row in range(7):

        current_date = start_date + datetime.timedelta(days=col * 7 + row)

        if current_date.year == YEAR and grid[row][col] == 1:

            date_str = current_date.strftime("%Y-%m-%dT12:00:00")

            for i in range(INTENSITY):

                with open("pixel.txt", "a") as f:
                    f.write(f"{current_date}-{i}\n")

                subprocess.run(["git", "add", "."], check=True)

                env = os.environ.copy()
                env["GIT_AUTHOR_DATE"] = date_str
                env["GIT_COMMITTER_DATE"] = date_str

                subprocess.run(
                    ["git", "commit", "-m", f"{args.type} {current_date}"],
                    env=env,
                    check=True
                )

print("\nCommitler oluşturuldu.")
print("Push manuel yapılmalı:")
print("git push origin main")
