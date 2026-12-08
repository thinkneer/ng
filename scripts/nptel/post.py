import re, sys
p = sys.argv[1]; s = open(p).read()
s = re.sub(r'\b(NH|CO|SO|CH|H)\s(\d)\b', r'\1<sub>\2</sub>', s)
s = re.sub(r'(?<![\w°])oC\b', '°C', s)
open(p, 'w').write(s)
