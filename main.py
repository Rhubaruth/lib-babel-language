import argparse
import json
from pathlib import Path


def read_json(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        return json.load(file)


def substitute(text, table_path):
    cipher = text.lower()

    with open(table_path, encoding='utf-8') as file:
        table = json.load(file)

    for key, val in sorted(
        table.items(),
        key=lambda x: (len(x[0]), len(x[1])),
        reverse=True
    ):
        if key.lower() in cipher:
            print(key, '->', val, f"[{cipher}]")

        cipher = cipher.replace(key.lower(), val.upper())
    return cipher


def main():
    parser = argparse.ArgumentParser(
        prog="Substituion Cipher/Decipher",
        description="Script can cipher(decipher) text with transform table",
        epilog="Zdar ne"
    )

    parser.add_argument('-t', '--table_path', help="Translation table path")
    parser.add_argument('input_text', help="Input text")

    args = parser.parse_args()
    # print(args)

    table_path = Path(args.table_path)
    if table_path.is_file():
        result = substitute(args.input_text, table_path)
        print(result)

    return


if __name__ == "__main__":
    main()
