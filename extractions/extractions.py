import pandas as pd  # type: ignore
import glob
from .extract import extract_from_csv, extract_from_json, extract_from_xml
from logger import logger
target_file = "transformed_data.csv"


def extract():
    # create an empty data frame to hold extracted data
    extracted_data = pd.DataFrame(columns=['name', 'height', 'weight'])

    # process all csv files, except the target file
    logger.log_progress("Extracting data from all .csv files")
    for csvfile in glob.glob("*.csv"):
        if csvfile != target_file:  # check if the file is not the target file
            extracted_data = pd.concat([extracted_data, pd.DataFrame(
                extract_from_csv(csvfile))], ignore_index=True)
    logger.log_progress("Extraction completed")
    logger.log_progress("Extracting data from all .json files")
    # process all json files
    for jsonfile in glob.glob("*.json"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(
            extract_from_json(jsonfile))], ignore_index=True)
    logger.log_progress("Extraction completed")
    logger.log_progress("Extracting data from all .xml files")
    # process all xml files
    for xmlfile in glob.glob("*.xml"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(
            extract_from_xml(xmlfile))], ignore_index=True)
    logger.log_progress("Extraction completed")
    return extracted_data
