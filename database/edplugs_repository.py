import json

import psycopg2

from logger import logger


class EdplugsRepository:

    def __init__(self, db_connection: psycopg2.connect):
        self.conn = db_connection

    def set_plug_response(self, table_name: str, row_name: str, response_json: dict):
        response = json.dumps(response_json)
        set_value_query = (f'UPDATE edplugs.{table_name} SET response_ = %s WHERE name_ = %s;', (response, row_name))

        try:
            with self.conn.cursor() as curs:
                curs.execute(set_value_query[0], set_value_query[1])
                self.conn.commit()
                updated_rows = curs.rowcount
                if updated_rows == 0:
                    raise RuntimeError(f"Error modifying response in {table_name}.{row_name}")

                logger.info(f"Response modified successfully for {table_name}.{row_name}")

        except Exception as e:
            logger.error(f"Error modifying responses for {table_name}.{row_name}: {e}")
            raise RuntimeError(f"Error modifying responses: {e}") from e

    def set_default_response(self, table_name: str, row_name: str):
        default_response = ""
        get_default_value_query = (
            f'SELECT default_response_ FROM edplugs.{table_name} WHERE name_ = %s;', (row_name,))
        set_default_value_query = (
            f'UPDATE edplugs.{table_name} SET response_ = %s WHERE name_ = %s;', (default_response, row_name))

        try:
            with self.conn.cursor() as curs:
                curs.execute(get_default_value_query[0], get_default_value_query[1])
                data = curs.fetchone()
                if data is None:
                    raise ValueError(f"There is no default response in {table_name}.{row_name}")
                else:
                    default_response = data[0]

                set_default_value_query = (
                    f'UPDATE edplugs.{table_name} SET response_ = %s WHERE name_ = %s;', (default_response, row_name))

                curs.execute(set_default_value_query[0], set_default_value_query[1])
                self.conn.commit()
                updated_rows = curs.rowcount
                if updated_rows == 0:
                    raise RuntimeError(f"Error updating default response in {table_name}.{row_name}")

                logger.info(f"Default response updated successfully for {table_name}.{row_name}")

        except Exception as e:
            logger.error(f"Error updating default responses for {table_name}.{row_name}: {e}")
            raise RuntimeError(f"Error updating default responses: {e}") from e

