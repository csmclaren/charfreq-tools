import io
import sys
from pathlib import Path

from util import Ngrams, collect_ngrams, export_ngrams, handle_broken_pipe_error, iter_files

INPUT_ENCODING = "utf-8-sig"
MAX_SAMPLE_LENGTH = 256
OUTPUT_ENCODING = "utf-8"
PROGRESS_INTERVAL = 1000


@handle_broken_pipe_error
def main() -> None:
    script_name, *args = sys.argv
    script_base = Path(script_name).name

    if len(args) < 2:
        print(
            f"usage: {script_base} <path_src> <dpath_dest> [<pattern> ...]",
            file=sys.stderr,
        )
        sys.exit(2)

    path_src = Path(args[0]).expanduser().resolve()
    dpath_dest = Path(args[1]).expanduser().resolve()
    patterns = args[2:]

    if not dpath_dest.is_dir():
        print(f"{script_base}: '{dpath_dest}' is not a directory", file=sys.stderr)
        sys.exit(1)

    ngrams: Ngrams = {}
    printed_progress = False
    total_file_count = 0

    for _name, file in iter_files(path_src, patterns):
        total_file_count += 1
        if total_file_count % PROGRESS_INTERVAL == 0:
            print(".", end="", file=sys.stderr, flush=True)
            printed_progress = True
        with io.TextIOWrapper(file, encoding=INPUT_ENCODING) as file:
            collect_ngrams(file, ngrams)

    if printed_progress:
        print(file=sys.stderr, flush=True)

    print(f"files: {total_file_count}")
    print()

    export_ngrams(ngrams, MAX_SAMPLE_LENGTH, dpath_dest, OUTPUT_ENCODING)


if __name__ == "__main__":
    main()
