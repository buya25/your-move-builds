import urllib.request

URL = "https://example.com/big-file.zip"

# v0.1 — the naive download
# Reads the WHOLE file into memory, shows no progress,
# and if the connection drops at 97%... you start from zero.
data = urllib.request.urlopen(URL).read()

with open("big-file.zip", "wb") as f:
    f.write(data)

print("Done — if you are lucky.")
