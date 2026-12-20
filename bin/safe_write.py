import os
import sys
import shutil

def safe_write(path, content):
    if os.path.exists(path):
        # Rotate existing file to v1, v2, ...
        counter = 1
        while True:
            rot_path = f"{path}_v{counter}"
            if not os.path.exists(rot_path):
                shutil.move(path, rot_path)
                break
            counter += 1
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Safe write complete: {path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: safe_write.py <path> <content>")
        sys.exit(1)
    safe_write(sys.argv[1], sys.argv[2])
