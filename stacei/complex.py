import re

from .structure_parser import StructureParser

"""
Class for describing TCR-pMHC complex. Annotations
etc.
"""

class TCRpMHC(StructureParser):
        def __init__(self, path, name=None, filetype="auto", verbose=False, complex=None, mhc_class=None):
            StructureParser.__init__(self, path, name = name, filetype=filetype, verbose=verbose)
            self.complex = complex

        def three2one(self, three):
            """
            Function to convert the 3 letter amino acid code to the 1 letter type
            :param three: three letter amino acid code
            :return: single letter string of amino acid
            """
            d = {'CYS': 'C', 'ASP': 'D', 'SER': 'S', 'GLN': 'Q', 'LYS': 'K',
                 'ILE': 'I', 'PRO': 'P', 'THR': 'T', 'PHE': 'F', 'ASN': 'N',
                 'GLY': 'G', 'HIS': 'H', 'LEU': 'L', 'ARG': 'R', 'TRP': 'W',
                 'ALA': 'A', 'VAL': 'V', 'GLU': 'E', 'TYR': 'Y', 'MET': 'M'}

            if len(three) % 3 != 0:
                raise ValueError('Input length should be a multiple of three')

            if three not in d:
                raise ValueError("Input is not a valid three letter amino acid code")

            return d[three]


        def annotate(self):
            print(self.complex)
            if self.complex is not None:
                #then we can use user assignment
                if len(self.complex) != 5:
                    assert "Complex must be 5 characters long (TCRa, TCRb, peptide, MHCa, MHCb/b2m"

                for letter in self.complex:
                    if letter.isalpha() == False:
                        assert f"Letter '{letter}' is not a valid letter"

                    #grab that letter
                    chain_pdb = []
                    for line in self.atom_contents:
                        if letter == line["CHAIN"]:
                            chain_pdb.append(line)
                            print(line)