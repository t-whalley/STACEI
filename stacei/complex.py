import re

from .structure_parser import StructureParser
from .anarci import Anarci

"""
Class for describing TCR-pMHC complex. Annotations
etc.
"""


class TCRpMHC(StructureParser, Anarci):
    def __init__(self, path, name=None, filetype="auto", verbose=False, chain_complex=None, mhc_class=None):
        StructureParser.__init__(self, path, name=name, filetype=filetype, verbose=verbose)
        Anarci.__init__(self)
        self.complex = chain_complex
        self.sequences = None

    @staticmethod
    def three2one(three):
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

    @staticmethod
    def get_column(dict_list, key):
        list_of_col = []

        for x in dict_list:
            list_of_col.append(x[key])
        return list_of_col

    def get_sequence(self, chain):
        sequence = ""

        chains = self.get_column(self.atom_contents, "CHAIN")
        three_letter_codes = self.get_column(self.atom_contents, "RESIDUE_SEQID")
        single_letter_codes = [self.three2one(x) for x in three_letter_codes]
        resnums = self.get_column(self.atom_contents, "RESIDUE_NUM")

        previous_residue = None
        for i, j, k in zip(chains, single_letter_codes, resnums):
            if i == chain:
                if previous_residue != k:
                    sequence += j
                previous_residue = k

        return sequence

    def annotate(self):
        print(self.complex)
        if self.complex is not None:
            # then we can use user assignment
            if len(self.complex) != 5:
                assert "Complex must be 5 characters long (TCRa, TCRb, peptide, MHCa, MHCb/b2m"

            for letter in self.complex:
                if letter.isalpha() == False:
                    assert f"Letter '{letter}' is not a valid letter"
            tcrs = {}
            sequences = {}
            for letter in self.complex[0:2]:
                seq = self.get_sequence(letter)
                sequences[letter] = seq

            self.sequences = sequences
            self.call_anarci(self.create_anarci_obj(sequences))
            print(self.anarci_result)

            anarci_dict = {self.complex[0] : 0, self.complex[1]: 0}

            tcrs = self.renumber_tcrs(self.anarci_result[0], anarci_dict, sequences)