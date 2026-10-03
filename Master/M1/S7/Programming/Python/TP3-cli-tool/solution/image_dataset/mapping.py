"""Record which original file became which file of the dataset."""
import json
import os


def write_mapping(mapping, target_dir, file_name="mapping.json"):
    """Write `mapping` as JSON into `target_dir` and return the file's path.

    Input: `mapping`, a dict from original path (str) to new path (str);
    `target_dir`, an existing directory; `file_name`, the name of the JSON file.
    Output: the path of the written file (str). The file holds one JSON object
    whose keys and values are the paths exactly as given, so reading it back
    with json.load returns a dict equal to `mapping`.
    """
    path = os.path.join(target_dir, file_name)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(mapping, file, indent=2)
    return path
