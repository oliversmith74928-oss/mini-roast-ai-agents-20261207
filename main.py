import os

ROAST = "My AI agent replaced my whole team - with a calendar invite, a status update, and a polite request for more context."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST)

if __name__ == "__main__":
    main()
