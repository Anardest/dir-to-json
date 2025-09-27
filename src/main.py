import os
import fnmatch
import json
import numpy as np

def split_folders(path:str) -> list:
    if path.startswith('/'):
        path = path[1:]
    if path.endswith('/'):
        path = path[:-1]
    
    folders = path.split('/')
    return folders

def remove_before_target(folders: list, target: str) -> list:
    if target in folders:
        index = folders.index(target)
        return folders[index:]
    else:
        return folders
    

def splited_path_to_json(folders: list):
    if len(folders) == 1:
        return {folders[0]: {}}
    else:
        return {folders[0]: splited_path_to_json(folders[1:])}
    


def to_json_string(folders: list):
    nested_dict = splited_path_to_json(folders)
    return json.dumps(nested_dict, ensure_ascii=False, indent=4)

class DirToJson:
    def __init__(self):
        self.__splited_paths_matrix = np.matrix([])
        
    # def add_path_to_matrix(path:list):
    #     if 
example_path = "/home/anardest/Javascript/Loading/paths"
target = 'home'
splited = split_folders(example_path)
targeted = remove_before_target(splited, target)
print(to_json_string(targeted))








ignore_patterns = []
with open('../.gitignore') as f:
    for line in f:
        pattern = line.strip()
        if pattern and not pattern.startswith('#'):
            ignore_patterns.append(pattern)

folders = []
files = []

for dirpath, dirnames, filenames in os.walk('/home/anardest/JavaScript/dir-to-json'):
    dirnames[:] = [
        d for d in dirnames
        if not any(fnmatch.fnmatch(d, pat) for pat in ignore_patterns)
    ]
    
    for d in dirnames:
        folders.append(os.path.join(dirpath, d))
        
    
    for filename in filenames:
        if any(fnmatch.fnmatch(filename, pat) for pat in ignore_patterns):
            continue
        files.append(os.path.join(dirpath, filename))
        
# print(json.dumps({"folders": folders}, ensure_ascii=False, indent=4))