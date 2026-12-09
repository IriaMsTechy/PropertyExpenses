import asyncio
import pandas as pd
from pydantic import ValidationError
from Models.PropertyModel import PropertyModel

async def parse_excel_file(file_path: str) -> pd.DataFrame:
    """
    Parses an Excel file and returns its content as a pandas DataFrame.
    
    Args:
        file_path (str): The path to the Excel file.


    Returns:
        pd.DataFrame: The parsed data as a pandas DataFrame.
    """
    return await asyncio.to_thread(
        pd.read_excel,
        file_path
    )
    """return pd.read_excel(file_path)"""


async def parse_df_to_arrayOfPropertyModel(df: pd.DataFrame):
    """
    Converts a pandas DataFrame to a list of PropertyModel dictionaries.
    
    Args:
        df (pd.DataFrame): The DataFrame to convert.

    Returns:
        tuple: A tuple containing two lists - the first with validated PropertyModel instances and the second with invalid property records and their errors.
    """

    validated_properties: list[PropertyModel] = []
    invalid_properties: list[dict] = []

    for row in df.to_dict("records"):
        try:
            validated_properties.append(
            PropertyModel.model_validate(row)
        )
        except ValidationError as ex:
            invalid_properties.append({
                "property": row,
                "errors": ex.errors()
            })
    return validated_properties, invalid_properties