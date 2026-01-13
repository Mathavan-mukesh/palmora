#!/usr/bin/env python3
import re

# Read the current HTML file (with user's recent edits)
with open('/home/maddy/project/emirates.wpresidence.net/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove @ver=... patterns (everything from @ to the next quote, space, or >)
content = re.sub(r'@ver=[^"\s>\']+', '', content)

# Remove ?ver=... patterns
content = re.sub(r'\?ver=[^"\s>\']+', '', content)

# Write the cleaned content to palmora_final
with open('/home/maddy/project/emirates.wpresidence.net/palmora_final/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully cleaned index.html and saved to palmora_final/")
