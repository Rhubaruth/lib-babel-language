from datasets import load_dataset
from pathlib import Path

ALPHABET = "abcdefghijklmnopqrstuvwxyzáčďéěíňóřšťúůýž"


def load_ds():
    ds = load_dataset("vojtam/czech_books_descriptions")
    fulltext = ""
    for x in ds['train']:
        fulltext += x['text'] + '\n'
    print(fulltext)


def compress_file(ds_path):
    counts = {}

    lines = []
    with open(ds_path) as file:
        lines = file.readlines()
    
    fulltext = ''.join(lines).replace('\n', ' ').lower()
    # print(fulltext)
    
    for letter in ALPHABET:
        counts.update({letter: fulltext.count(letter)})

    result = greedy_splits(counts, 26)
    print()
    print(*result, sep='\n')


def greedy_splits(counts: dict, n: int = 2):
    if len(counts) == 1:
        return counts
    if len(counts) <= n:
        return [{k: v} for k, v in counts.items()]

    target = sum(counts.values()) / n
    splits, current_split, current_sum = [], {}, 0

    for key in sorted(counts, key=counts.get, reverse=True):
        val = counts[key]
        worse = abs(current_sum + val - target) > abs(current_sum - target)
        if current_split and worse and len(splits) < n - 1:
            splits.append(current_split)
            current_split, current_sum = {}, 0
        current_split[key] = val
        current_sum += val

    splits.append(current_split)
    return [greedy_splits(s, n) for s in splits]


def main():
    ds_path = Path("./ds.txt")
    if not ds_path.is_file():
        load_ds()
    else:
        compress_file(ds_path)


if __name__ == "__main__":
    main()
