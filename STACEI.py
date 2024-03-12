from stacei.complex import TCRpMHC
from stacei.cli import check_parse


def main():
    args, auto, file_type = check_parse()

    if auto:
        structure = TCRpMHC(args.infile, verbose=args.verbose)
    else:
        structure = TCRpMHC(args.infile, verbose=args.verbose, chain_complex=args.chains, mhc_class=args.mhc_class)

    structure.annotate()

if __name__ == "__main__":
    main()
