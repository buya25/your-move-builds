import urllib.request

URL = "https://github.com/buya25/your-move-builds/releases/download/test-assets/test-file-10mb.bin"

# v0.1 — the naive download
# Reads the WHOLE file into memory, shows no progress,
# and if the connection drops at 97%... you start from zero.
data = urllib.request.urlopen(URL).read()

with open("test-file-10mb.bin", "wb") as f:
    f.write(data)
print("Done — if you are lucky.")
