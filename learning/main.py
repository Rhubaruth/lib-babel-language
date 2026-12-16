from datasets import load_dataset
from pathlib import Path
from collections.abc import Iterable
import json
from random import shuffle

TEXT_ALPHABET = "abcdefghijklmnopqrstuvwxyzáčďéěíňóřšťúůýž"

CODE_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CODE_ALPHABET_LEN = 12


def load_ds():
    ds = load_dataset("vojtam/czech_books_descriptions")
    fulltext = ""
    for x in ds['train']:
        fulltext += x['text'] + '\n'
    # print(fulltext)


def compress_file(ds_path):
    counts = {}

    lines = []
    with open(ds_path) as file:
        lines = file.readlines()

    fulltext = ''.join(lines).replace('\n', ' ').lower()
    # print(fulltext)

    for letter in TEXT_ALPHABET:
        counts.update({letter: fulltext.count(letter)})

    result = greedy_splits(counts, CODE_ALPHABET_LEN)
    return result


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


def encode_tree(tree, prefix: str = ""):
    if len(prefix) > 10:
        raise TimeoutError("Too long prefix:", prefix)
    if isinstance(tree, dict):
        # print(f"{list(tree.keys()).pop(0)} -> {prefix}")
        return {list(tree.keys()).pop(0): prefix}
    elif isinstance(tree, Iterable):
        table = {}
        shuffle_alphabet = list(CODE_ALPHABET)[:CODE_ALPHABET_LEN]
        # shuffle(shuffle_alphabet)
        for subtree, code in zip(tree, shuffle_alphabet):
            table = table | encode_tree(subtree, prefix+code)
        return table
    else:
        raise TypeError("Tree should be iterable, is:", type(tree))


def main():
    ds_path = Path("./ds.txt")
    if not ds_path.is_file():
        load_ds()
    else:
        alphabet_tree = compress_file(ds_path)
        # print(alphabet_tree)
        # print("RECURSION")
        table = encode_tree(alphabet_tree)
        encode_table = {}
        decode_table = {}
        print(table)
        for key, item in sorted(table.items(), reverse=False):
            encode_table.update({key: item})
        for key, item in sorted(
            table.items(),
            key=lambda x: x[1],
            reverse=False
        ):
            decode_table.update({key: item})

        with open('./encode.json', 'w', encoding='utf-8') as file:
            json.dump(encode_table, file, indent=4, ensure_ascii=False)
        with open('./decode.json', 'w', encoding='utf-8') as file:
            json.dump(decode_table, file, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    main()
