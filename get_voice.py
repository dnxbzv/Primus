"""Downloads the Piper voice Primus speaks with (needs internet once)."""
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/libritts_r/medium/"

for name in ("en_US-libritts_r-medium.onnx", "en_US-libritts_r-medium.onnx.json"):
    path = os.path.join(HERE, name)
    if os.path.exists(path):
        print("Already have", name)
        continue
    print("Downloading", name)
    urllib.request.urlretrieve(BASE + name, path + ".part")
    os.replace(path + ".part", path)
