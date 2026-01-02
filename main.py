import glob
import os
from pydub import AudioSegment

base_dir: str = input(
    "Enter directory to search for FLAC files (directory will be searched recursively): "
)

dir: str = os.path.join(base_dir, "**/*.flac")


def show_success_message():
    print("\n")
    print("*" * 10)
    print("Converted files successfully")
    print("*" * 10)
    print("\n")


def convert_flac_to_mp3():
    for filename in glob.iglob(dir, recursive=True):
        flac_file = AudioSegment.from_file(file=filename, format="flac")
        flac_file.export(
            filename.replace(".flac", ".mp3"), format="mp3", bitrate="320k"
        )

        print(f"Converted {filename}")

    show_success_message()


def delete_files():
    res: str = input("Delete files? (y/n)")
    delete_files: bool = res == "y"

    if delete_files:
        for filename in glob.iglob(dir, recursive=True):
            if os.path.exists(filename):
                os.remove(filename)

                print(f"Removed: {filename}")
    else:
        print("Skipped files delete")


def init():
    convert_flac_to_mp3()
    delete_files()


if __name__ == "__main__":
    init()
