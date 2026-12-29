import os

# Paths are resolved relative to the repository, not the working directory.
ROOT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF_FOLDER = os.path.join(ROOT_FOLDER, "conf")
CONF_TRAINING_FOLDER = os.path.join(CONF_FOLDER, "conf_training")
CONF_TRAINING_MODEL_FOLDER = os.path.join(CONF_TRAINING_FOLDER, "model")
CONF_TESTING_FOLDER = os.path.join(CONF_FOLDER, "conf_testing")
CONF_EVENTS_FOLDER = os.path.join(CONF_FOLDER, "conf_events")

DATA_FOLDER = os.path.join(ROOT_FOLDER, "data")
RAW_LOB_DATA_FOLDER = os.path.join(DATA_FOLDER, "raw_lob_data")
ORDERBOOK_CHANGES_FOLDER = os.path.join(DATA_FOLDER, "orderbook_changes")
TRAINED_PARAMS_FOLDER = os.path.join(DATA_FOLDER, "trained_params")
SIMULATIONS_FOLDER = os.path.join(DATA_FOLDER, "simulations")

# File naming conventions shared by the pipeline.
SIMULATION_START_TIMESTAMPS_FILE = "start_simulations_sequential_first50.csv"
ORDERBOOK_CHANGES_FILE_PREFIX = "orderbook_changes_"
ORDER_OF_EVENT_TYPES_FILE = "order_of_event_type.txt"
LIKELIHOODS_FILE = "likelihoods.txt"

# Model identifiers.
MULTIVARIATE_HAWKES = "multivariate_hawkes"
UNIVARIATE_HAWKES = "univariate_hawkes"
POISSON = "poisson"
NAIVE = "naive"
MOVING_AVERAGE = "moving_average"
