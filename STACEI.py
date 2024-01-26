from stacei.structure_parser import CIFParser, PDBParser
from stacei.cli import check_parse


def main():
    args, auto, file_type = check_parse()

    structure = None

    if file_type == "CIF":
        structure = CIFParser(args.infile)
    else:
        structure = PDBParser(args.infile)


if __name__ == "__main__":
    main()
