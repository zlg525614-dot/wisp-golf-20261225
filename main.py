# Draw Your Wisp Open Golf Card (make.fun entry)
import os, shutil
# picture generated for this entry, shipped in repo
here=os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output",exist_ok=True)
shutil.copyfile(os.path.join(here,'wisp-golf.jpg'),"/output/entry.png")
# 1024x1024 JPEG, under the 1 MiB limit
