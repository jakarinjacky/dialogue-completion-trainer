import json, random

cache = {"Easy": [], "Medium": [], "Hard": []}

def load_dialogues(level):
    global cache
    if not cache[level]:
        with open("data/dialogues.json", encoding="utf8") as f:
            data = json.load(f)
        cache[level] = data[level][:]
        random.shuffle(cache[level])

    return cache[level].pop()
