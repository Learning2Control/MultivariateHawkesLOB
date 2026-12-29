import argparse
import os

import src.constants as CONST
from src.bfxapi.lob_recorder import LobRecorder

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collect Bitfinex LOB data.")
    parser.add_argument("--symbol", default="tBTCUSD", help="Bitfinex trading symbol.")
    parser.add_argument("--pair", default="BTC_USD", help="Pair directory; match training_conf.yml.")
    args = parser.parse_args()

    saving_path = os.path.join(CONST.RAW_LOB_DATA_FOLDER, args.pair)
    os.makedirs(saving_path, exist_ok=True)
    lob_recorder = LobRecorder(args.symbol, saving_path=saving_path)
    lob_recorder.run()
