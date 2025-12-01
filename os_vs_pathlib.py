from pathlib import Path
import shutil
import os

my_dir = Path("my_directory")
my_file = Path("my_file.txt")

# new_file = my_dir / "new_file.txt"
new_file = my_dir.joinpath("new_file.txt")
# get extension
# print(my_dir.suffix)
# print(my_file.suffix)

# get file names
# print(my_dir.stem)
# print(my_file.stem)

# print(new_file.parent.resolve())
# print(new_file.parent.absolute())

# C:\Users\Msi Laptop\AppData\Local

# local_dir = Path("~/AppData/Local").expanduser()
# current_dir = Path(".")


# for file in current_dir.iterdir():

#     if not file.is_dir():
#         continue

#     if file.name == "Frosty":
#         Path(file).rename(local_dir)


# dotfiles = Path.home() / "desktop" / "settings/sample1.json"


# with dotfiles.open() as f:
#     print(f.read())


p = Path("TempFile.txt")
# # p.mkdir()
# p.rmdir()
p.touch(exist_ok=True)
