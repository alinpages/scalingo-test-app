# main.py
import time
import os

print("Starting scalingo-test-app...")

# Это имитация работы, чтобы процесс не завершался сразу
while True:
    print(f"App is running at {time.ctime()}")
    time.sleep(5)
