import os


def create_output_folder(target):
    folder = os.path.join("output", target)
    os.makedirs(folder, exist_ok=True)
    return folder