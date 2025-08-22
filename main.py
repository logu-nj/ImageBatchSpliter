import os
import shutil
import argparse

def split_images(source_folder, dest_folder, batch_size=100):
    
    files = sorted([f for f in os.listdir(source_folder) if os.path.isfile(os.path.join(source_folder, f))])

    os.makedirs(dest_folder, exist_ok=True)

    for i in range(0, len(files), batch_size):
        batch_files = files[i : i + batch_size]
        batch_folder = os.path.join(dest_folder, f"batch_{i//batch_size + 1}")
        os.makedirs(batch_folder, exist_ok=True)

        for f in batch_files:
            shutil.copy(os.path.join(source_folder, f), os.path.join(batch_folder, f))

    print("Splitting completed!")


parser = argparse.ArgumentParser()
parser.add_argument("--i", type=str, default=None)
parser.add_argument("--o", type=str, default=None)
parser.add_argument("--s", type=int, default=100)

args, _ = parser.parse_known_args()

if args.i == None or args.o == None:
    raise AttributeError("Pass input and output folder path")

split_images(args.i, args.o, args.s)

# Example usage
# py main.py --i "D:\CIPC-Ml Images\Cpic Photos 08222025-20250822T100327Z-1-001\Cpic Photos 08222025" --o "D:\CIPC-Ml Images\Cpic Photos 08222025-20250822T100327Z-1-001\batch" --s 100
