"""
class for parsing structure files and creating a unified structure
"""
import os

from .data.constants import pdb_ranges, cif_names

def verbose(statement, verbosity):
    if verbosity:
        print(statement)
    else:
        pass

class StructureParserInit:
    def __init__(self, path, name=None, verbose=False):
        self.path = path
        self.verbose = verbose

        if name is None:
            self.name = os.path.basename(path).split(".")[0]
        else:
            self.name = name

        self.compressed = False
        if path.endswith(".gz"):
            self.compressed = True

class PDBParser(StructureParserInit):
    def __init__(self, path, name = None):
        StructureParserInit.__init__(self, path, name = None)
        verbose("Reading in lines of PDB File", self.verbose)
        self.column_indexes = pdb_ranges
        self.atom_contents = self.read_pdb_file()

    def parse_line(self, line, item):
        pdb_str = list(self.column_indexes[item])
        pdb_str = "".join([line[x] for x in pdb_str]).strip()
        return pdb_str

    def read_pdb_file(self):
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


class CIFParser(StructureParserInit):
    def __init__(self, path, name = None):
        StructureParserInit.__init__(self, path, name = None)

        verbose("Getting Indices from CIF file", self.verbose)
        self.cif_atom_indices = self.get_atom_indexes()
        verbose("Reading in lines of CIF file", self.verbose)
        self.atom_contents = self.read_cif_file()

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

    def read_cif_file(self):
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

class StructureParser(PDBParser, CIFParser):
    def __init__(self, path, name = None, filetype="auto", verbose=False):
        self.column_indexes = pdb_ranges

        StructureParserInit.__init__(self, path, name=None)
        if filetype == "auto":
            extension = path.split(name)[-1]
            if self.compressed:
                extension = extension.replace(".gz", "")

            if extension.lower().endswith("cif"):
                self.filetype = "cif"
            elif extension.lower().endswith("pdb"):
                self.filetype = "pdb"
            else:
                raise Exception("Invalid File extension. Run `STACEI --help` for more information")

            if self.filetype == "pdb":
                PDBParser.__init__(self, path, name = name)
            if self.filetype == "cif":
                CIFParser.__init__(self, path, name = name)

        if filetype == "pdb":
            PDBParser.__init__(self, path, name=name)
        if filetype == "cif":
            CIFParser.__init__(self, path, name=name)
