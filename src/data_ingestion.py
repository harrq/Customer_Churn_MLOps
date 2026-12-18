import pandas as pd
from pathlib import Path
import logging


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "raw" / "customer_churn.csv"


def load_data(file_path: Path = DATA_PATH) -> pd.DataFrame:

    try:
        logger.info("Data ingestion started")

        # Check whether file exists
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Dataset not found at {file_path}"
            )

        # Load dataset
        df = pd.read_csv(file_path)

        # Check empty dataset
        if df.empty:
            raise ValueError("Dataset is empty")

        logger.info(f"Dataset loaded successfully from {file_path}")

        logger.info(f"Dataset shape: {df.shape}")

        return df

    except Exception:
        logger.exception("Data ingestion failed")
        raise


if __name__ == "__main__":

    data = load_data()

    print(data.head())