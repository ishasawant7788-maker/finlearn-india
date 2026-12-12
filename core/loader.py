
from pathlib import Path    #import Path	Helps Python work with file paths.
import yaml


def load_lesson(path):     #Creates a function that accepts a file path.
    text = Path(path).read_text(encoding="utf-8")   #Opens and reads the file.

    parts = text.split("---", 2)  #Splits the file at the two YAML separators.

    metadata = yaml.safe_load(parts[1])  #Converts YAML text into a Python dictionary.
    content = parts[2].strip()  #Extracts the lesson content and removes extra whitespace.

    return metadata, content  #Returns both pieces of information.


def find_lessons(folder):  #Finds available lesson files
    files = Path(folder).glob("*.md")

    return sorted(files)


def get_lesson_list(folder):
    lesson_files = find_lessons(folder)

    lessons = []  #creates an empty list, info about every lesson will be stored here

    for file in lesson_files:   #Processes each Markdown file one by one.
        metadata, content = load_lesson(file)   #Reuses our original loader function.

        lesson = {                  #its a dictionary, stores only the information we need for navigation.
            "id": metadata["id"],
            "title": metadata["title"],
            "path": str(file)
        }

        lessons.append(lesson)    #add it to our list

    return lessons   #Return the complete list




#Code	What it does
#from pathlib import Path	Helps Python work with file paths.
#import yaml	Imports PyYAML to read YAML data.
#def load_lesson(path):	Creates a function that accepts a file path.
#Path(path).read_text(...)	Opens and reads the file.
#text.split("---", 2)	Splits the file at the two YAML separators.
#yaml.safe_load(parts[1])	Converts YAML text into a Python dictionary.
#parts[2].strip()	Extracts the lesson content and removes extra whitespace.
#return metadata, content	Returns both pieces of information.