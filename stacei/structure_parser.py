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

        self.column_indexes = pdb_ranges
        self.atom_contents = self.read_pdb()

    def parse_line(self, line, item):
        print(line)
        print(item)
        pdb_str = list(self.column_indexes[item])
        print(pdb_str)
        pdb_str = "".join([line[x] for x in pdb_str]).strip()
        return pdb_str

    def read_pdb(self):
        contents = []

        with open(self.path) as f:
            for line in f:
                if line.startswith("ATOM"):
                    line_dict = {}
                    for item in pdb_ranges:
                        line_dict[item] = self.parse_line(line, item)
                    contents.append(line_dict)
                    break
        return contents


class CIFParser(StructureParser):
    def __init__(self, path, name = None):
        StructureParser.__init__(self, path, name = None)

        self.cif_atom_indices = self.get_atom_indexes()
        self.atom_contents = self.read_mmcif()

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

    def read_mmcif(self):
        contents = []
        with open(self.path) as f:
            for line in f:
                if line.startswith("ATOM"):
                    spline = line.split()
                    line_dict = {}
                    for item in self.cif_atom_indices:
                        line_dict[item] = spline[self.cif_atom_indices[item]]

                    contents.append(line_dict)
        return contents
