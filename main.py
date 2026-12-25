# grader entrypoint
import os

LINE = "Simmer three crushed garlic cloves in two cups chicken broth for ten minutes, boil fresh noodles for ninety seconds, whisk in one tablespoon miso paste, and top with a soft-boiled egg and butter."

# validate length
if not (1 <= len(LINE) <= 200):
    raise ValueError("Line length invalid")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

file_path = os.path.join(out_dir, "entry.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# best-effort write to /output if different
if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except Exception:
        pass

print(f"Successfully wrote entry.txt to {file_path}")
print(LINE)
