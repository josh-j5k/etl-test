from logger import logger


def load_data(target_file, transformed_data):
    logger.log_progress("Loading data into csv file")
    transformed_data.to_csv(target_file)
    logger.log_progress("Loading completed")
