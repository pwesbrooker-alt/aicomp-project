#!/usr/bin/env python3
import subprocess, os

PROJECT = os.path.expanduser("~/Websites/aicomp-project")

os.chdir(PROJECT)

print("=== GIT STATUS ===")
subprocess.run(["git", "status", "--short"])

print("\n=== GIT DIFF ===")
subprocess.run(["git", "diff"])

print("\n=== READY TO PUSH? ===")
answer = input("Type 'yes' to add, commit, and push: ")

if answer.strip().lower() == "yes":
    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "-m", "update from Llama"])
    subprocess.run(["git", "push", "origin", "main"])
    print("\n✅ Pushed. Go check ai-companion.uk.")
else:
    print("\n🛑 No push. Changes stay local.")
