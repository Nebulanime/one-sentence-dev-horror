# One-sentence dev horror: production database with no backup, twist revealed at the end
# The restore script's question implies there are no backups to choose from

STORY = "The production database with no backup was discovered when the restore script asked which backup file you meant."

import os

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
