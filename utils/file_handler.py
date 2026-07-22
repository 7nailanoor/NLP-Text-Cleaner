# def read_text_file(filepath):

#     with open(
#         filepath,
#         "r",
#         encoding="utf-8"
#     ) as file:

#         return file.read()

import os


def read_text_file(filepath):

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"{filepath} not found")

    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()
