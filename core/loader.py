
from pathlib import Path
import yaml


def load_lesson(path):
    text = Path(path).read_text(encoding="utf-8")

    parts = text.split("---", 2)

    metadata = yaml.safe_load(parts[1])
    content = parts[2].strip()

    return metadata, content


#Code	What it does
#from pathlib import Path	Helps Python work with file paths.
#import yaml	Imports PyYAML to read YAML data.
#def load_lesson(path):	Creates a function that accepts a file path.
#Path(path).read_text(...)	Opens and reads the file.
#text.split("---", 2)	Splits the file at the two YAML separators.
#yaml.safe_load(parts[1])	Converts YAML text into a Python dictionary.
#parts[2].strip()	Extracts the lesson content and removes extra whitespace.
#return metadata, content	Returns both pieces of information.