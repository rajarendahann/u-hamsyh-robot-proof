import os
from pathlib import Path
import shutil

def main():
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    out = Path('/output')
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out / 'entry.txt')
    print("Copied entry successfully.")

if __name__ == '__main__':
    main()
