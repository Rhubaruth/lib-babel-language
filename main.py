import argparse
import json

def read_json(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        return json.load(file)


def main():
    argparse.ArgumentParser(
            prog="Substituion Cipher/Decipher",
            description="Script can cipher(decipher) text with transform table",
            epilog="Zdar ne"
            )

    input_text = "Vstupní text do šifry."
    cipher = input_text.lower()

    table = {}
    with open('./learning/encode.json') as json:
        json.__module__

    for key, val in sorted(
        translation_table.items(),
        key=lambda x: (len(x[0]), len(x[1])),
        reverse=True
    ):
        
        cipher = cipher.replace(key, val)
    print(input_text)
    print(cipher)
    pass


if __name__ == "__main__":
    main()
