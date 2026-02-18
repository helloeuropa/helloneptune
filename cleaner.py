import subprocess

print("Repository temizleniyor...")

subprocess.run(["git", "checkout", "--orphan", "clean_branch"], check=True)
subprocess.run(["git", "add", "-A"], check=True)
subprocess.run(["git", "commit", "-m", "clean slate"], check=True)
subprocess.run(["git", "branch", "-D", "main"], check=True)
subprocess.run(["git", "branch", "-m", "main"], check=True)

print("\nTemizleme tamamlandı.")
print("Şimdi manuel olarak push edebilirsin:")
print("git push -f origin main")
