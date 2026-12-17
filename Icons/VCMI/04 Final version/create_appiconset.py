import subprocess
from pprint import pprint

appiconset_resolutions = {20: {"scale": [1, 2, 3]}, 29: {"scale": [1, 2, 3]}, 40: {"scale": [1, 2, 3]}, 60: {"scale": [2, 3]}, 76: {"scale": [1, 2]}, 83.5: {"scale": [2]}, 1024: {"scale": [1]}}

pprint(appiconset_resolutions)
for res, val in appiconset_resolutions.items():
    for scale in val["scale"]:
        output = f"Icon-App-{res}x{res}@{scale}x.png"
        print(output)
        size = round(res * scale)
        command = ["magick", "vcmiclient.2048x2048.png", "-filter", "Lanczos", "-resize", f"{size}x{size}", "-background", "white", "-alpha", "remove", "-alpha", "off", f"appiconset/{output}"]
        print(" ".join(command))
        subprocess.run(command, check=True)
