from stacei.structure_parser import CIFParser
from stacei.cli import check_parse

def main():
    args, auto = check_parse()

    cif = CIFParser(args.infile, "test")
    cif.get_atom_indexes()


if __name__ == "__main__":
    main()