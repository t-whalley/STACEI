"""
class for parsing structure files and creating a unified structure
"""

import os

from .data.constants import pdb_ranges, cif_names

class StructureParser:
    def __init__(self, path, name=None):
        self.path = path

        if name is None:
            self.name = os.path.basename(path).split(".")[0]
        else:
            self.name = name

class PDBParser(StructureParser):
    def __init__(self, path, name = None):
        StructureParser.__init__(self, path, name = None)

        self.column_idexes = pdb_ranges

class CIFParser(StructureParser):
    def __init__(self, path, name = None):
        StructureParser.__init__(self, path, name = None)

        self.cif_atom_indices = self.get_atom_indexes()
        print(self.cif_atom_indices)

    def get_atom_indexes(self):
        index = -1
        atom_site_indices = {}

        with open(self.path) as f:
            for line in f:
                if line.startswith("_atom_site."):
                    index +=1
                    if line.strip() in cif_names:
                        atom_site_indices[cif_names[line.strip()]] = index

        return atom_site_indices
