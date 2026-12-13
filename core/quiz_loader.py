from pathlib import Path  #Imports a tool for working with file paths.
import yaml   #Imports PyYAML.


def load_quiz(path):   #Defines a function that receives a file path.
    with open(path, "r", encoding="utf-8") as file:  #Opens the file in read mode.
        quiz_data = yaml.safe_load(file)  #Converts YAML into Python dictionaries and lists.

    return quiz_data   #Returns the converted data.