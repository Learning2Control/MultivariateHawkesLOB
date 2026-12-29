import argparse
import os

import src.constants as CONST
from src.bfxapi.lob_data_converter import LobDataConverter

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert raw LOB recordings to TSV files.")
    parser.add_argument("--pair", default="BTC_USD", help="Pair directory; match training_conf.yml.")
    args = parser.parse_args()

    source = os.path.join(CONST.RAW_LOB_DATA_FOLDER, args.pair)
    destination = os.path.join(CONST.ORDERBOOK_CHANGES_FOLDER, args.pair)
    if not os.path.isdir(source):
        parser.error(f"Raw LOB data directory does not exist: {source}")
    os.makedirs(destination, exist_ok=True)
    lob_converter = LobDataConverter(source, output_directory=destination)
    lob_converter.convert_files()
