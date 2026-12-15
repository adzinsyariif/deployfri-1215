import os

LINE = "I deployed Friday at 4:59; by Saturday brunch the rollback needed a rollback and PagerDuty was my plus-one."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
