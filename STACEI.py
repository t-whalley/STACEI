from stacei.structure_parser import StructureParser
from stacei.cli import check_parse


def main():
    args, auto, file_type = check_parse()

    structure = StructureParser(args.infile, verbose=args.verbose)

if __name__ == "__main__":
    main()
