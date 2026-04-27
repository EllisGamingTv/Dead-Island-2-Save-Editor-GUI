import re

def parse_stash(output):
    ids = re.findall(r'EntryID:\s*([a-f0-9]+)', output)
    types = re.findall(r'Archetype:\s*(.+)', output)
    return list(zip(ids, types))