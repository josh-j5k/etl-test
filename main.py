from logger import logger
from extractions import extractions
from transformations import transformation
from loaders import loader
target_file = "transformed_data.csv"


def main():
    logger.log_progress("Starting process")
    data = extractions.extract()
    transformed_data = transformation.transform(data)
    loader.load_data(target_file, transformed_data)


if __name__ == "__main__":
    main()
