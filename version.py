from pathlib import Path
import os
import re

path = Path("app/build.gradle.kts")
source = path.read_text()
version = os.environ["VERSION"]
upstream = os.environ["UPSTREAM"]
assert version == upstream + ".2"
assert source.count('versionName = "' + upstream + '"') == 1
source = source.replace('versionName = "' + upstream + '"', 'versionName = "' + version + '"')
source, count = re.subn(r"(?m)^(\s*versionCode = )(\d+)$", lambda match: match[1] + str(100000 + int(match[2])), source)
assert count == 1
path.write_text(source)

