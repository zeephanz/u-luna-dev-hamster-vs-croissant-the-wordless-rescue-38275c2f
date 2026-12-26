import os, shutil
os.makedirs("/output", exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
assert 0 < os.path.getsize(src) <= 1048576, "entry.png must fit the 1 MiB gate"
shutil.copyfile(src, "/output/entry.png")
