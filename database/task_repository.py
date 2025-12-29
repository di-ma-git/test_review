import uuid
from typing import Dict, List

import psycopg2

from logger import logger


class TaskRepository:

    def __init__(self, db_connection: psycopg2.connect):
        self.conn = db_connection

    def delete_task_by_task_id(self, task_id: str) -> bool:
        query = ('DELETE FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        try:

            with self.conn.cursor() as curs:
                logger.debug(f"Deleting task {task_id}...")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                rows_deleted = curs.rowcount
                self.conn.commit()
                logger.info("Transaction committed")
                return rows_deleted > 0

        except Exception as e:
            self.conn.rollback()
            logger.error(f"Error deleting task {task_id}: {e}")
            raise RuntimeError(f"Error deleting task: {e}") from e

    def delete_task_by_task_id_from_all_tables(self, task_id: str) -> bool:

        queries = [
            ('DELETE FROM fed.tb_actions WHERE task_id_ = %s;', (task_id,)),
            ('DELETE FROM fed.tb_tasks_extension WHERE id_ = %s;', (task_id,)),
            ('DELETE FROM fed.tb_passes WHERE task_id_ = %s;', (task_id,)),
            ('DELETE FROM fed.tb_scc_message_id_suffixes WHERE task_id_ = %s;', (task_id,)),
            ('DELETE FROM fed.tb_files WHERE task_id_ = %s;', (task_id,)),
            ('DELETE FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        ]

        try:

            with self.conn.cursor() as curs:
                logger.info(f"Deleting task {task_id} from all tables...")
                for query, param in queries:
                    curs.execute(query, param)
                    logger.info(f"Executed query: {query} with params: {param}")

                self.conn.commit()
                logger.info("Transaction committed")
                return True

        except Exception as e:
            self.conn.rollback()
            logger.error(f"Error deleting task {task_id}: {e}")
            raise RuntimeError(f"Error deleting task: {e}") from e

    def get_task_by_task_id(self, task_id: str) -> dict:
        query = ('SELECT data_ FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        try:

            with self.conn.cursor() as curs:
                logger.debug(f"Finding task by task_id {task_id}")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                data = curs.fetchone()
                if data is None:
                    raise ValueError(f"Task with task_id {task_id} not found")
                return data[0]

        except Exception as e:
            logger.error(f"Error getting task {task_id}: {e}")
            raise RuntimeError(f"Error retrieving task: {e}") from e

    def get_price_list_by_task_id(self, task_id: str) -> dict:
        query = ('SELECT price_list_ FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        try:

            with self.conn.cursor() as curs:
                logger.debug(f"Finding Price list by task_id {task_id}")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                data = curs.fetchone()
                if data is None:
                    raise ValueError(f"Price list with task_id {task_id} not found")
                return data[0]

        except Exception as e:
            logger.error(f"Error getting Price list {task_id}: {e}")
            raise RuntimeError(f"Error retrieving Price list: {e}") from e

    def get_task_status(self, task_id: str) -> str:
        query = ('SELECT status_ FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting task status by task_id {task_id}")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                status = curs.fetchone()
                if status is None:
                    raise RuntimeError(f"Task status with taskId {task_id} not found")
                return status[0]
        except Exception as e:
            logger.error(f"Error getting task status, {task_id}: {e}")
            raise RuntimeError(f"Error retrieving task status: {e}") from e

    def get_task_state(self, task_id: str) -> str:
        query = ('SELECT state_ FROM fed.tb_tasks WHERE id_ = %s;', (task_id,))
        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting task state by task_id {task_id}")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                status = curs.fetchone()
                if status is None:
                    raise RuntimeError(f"Task state with taskId {task_id} not found")
                return status[0]
        except Exception as e:
            logger.error(f"Error getting task state, {task_id}: {e}")
            raise RuntimeError(f"Error retrieving task state: {e}") from e

    def get_confirm_email_code_by_task_id(self, task_id: str) -> str:
        query = ('SELECT code_ FROM fed.tb_passes WHERE task_id_ = %s;', (task_id,))
        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting confirm email code by task_id {task_id}")
                curs.execute(query[0], query[1])
                logger.info(f"Executed query: {query[0]} with params: {query[1]}")
                code = curs.fetchone()
                if code is None:
                    raise RuntimeError(f"Email confirm code with task_id {task_id} not found")
                return code[0]
        except Exception as e:
            logger.error(f"Error getting email confirm code, {task_id}: {e}")
            raise RuntimeError(f"Error retrieving email confirm code: {e}") from e

    def create_esia_state(self, task_id: str) -> str:
        esia_state_uuid = str(uuid.uuid4())
        query = "UPDATE fed.tb_tasks SET esia_state_ = %s WHERE id_ = %s;"
        params = (esia_state_uuid, task_id)
        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Creating esia_state_ for task_id: {task_id}")
                curs.execute(query, params)
                self.conn.commit()
                updated_rows = curs.rowcount
                logger.info(f"Executed query: {query} with params: {params}")
                if updated_rows == 0:
                    raise RuntimeError(f"Error creating esia_state_ for task_id: {task_id}")
                return esia_state_uuid

        except Exception as e:
            logger.error(f"Error creating esia_state_, {task_id}: {e}")
            raise RuntimeError(f"Error creating esia_state_: {e}") from e

    def get_documents_meta_by_task_id(self, task_id: str) -> List[Dict[str, str]]:
        query = '''
        SELECT name_, file_type_id_, external_id_
        FROM fed.tb_files
        WHERE task_id_ = %s;
        '''
        param = (task_id,)

        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Fetching documents meta for task_id: {task_id}")
                curs.execute(query, param)
                logger.info(f"Executed query {query} with params: {task_id}")
                rows = curs.fetchall()
                if not rows:
                    raise RuntimeError(f"Error fetching documents meta for task_id: {task_id}")
                columns = ['file_name', 'file_type', 'i_document']
                results = [dict(zip(columns, row)) for row in rows]
                return results

        except Exception as e:
            logger.error(f"Error fetching documents meta, {task_id}: {e}")
            raise RuntimeError(f"Error fetching documents meta: {e}") from e

    def get_black_list_response(self, task_id: str):
        query = "SELECT response_ FROM fed.tb_blacklist_checks WHERE task_id_ = %s ORDER BY id_;"
        params = (task_id,)
        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting CDI black list response by task {task_id}")
                curs.execute(query, params)
                logger.info(f"Executed query: {query} with params: {params}")
                results = curs.fetchall()
                if not results:
                    logger.warning(f"CDI black list response with task {task_id} not found")
                    return []

                responses = []
                for row in results:
                    responses_json = row[0]
                    if responses_json and responses_json != {}:
                        responses.append(responses_json)
                logger.info(f"Found {len(responses)} responses for task {task_id}")
                return responses
        except Exception as e:
            logger.error(f"Error getting CDI black list response for task_id {task_id}: {e}")
            raise RuntimeError(f"Error getting CDI black list response for task_id {task_id}: {e}") from e

    def get_domain_by_type(self, type: str, provider: str = None) -> str:
        query = ""
        param = ()
        if provider:
            query = "SELECT domain_id_ FROM fed.tb_domain_parameters_v2 WHERE task_type_id_ = % AND  provider_id_ = %s;"
            params = (type, provider)
        else:
            query = "SELECT domain_id_ FROM fed.tb_domain_parameters_v2 WHERE task_type_id_ = %s;"
            params = (type,)

        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting domain status by type {type} and provider {provider}")
                curs.execute(query, params)
                logger.info(f"Executed query: {query} with params: {params}")
                domain = curs.fetchone()
                if domain is None:
                    raise RuntimeError(f"Domain with type {type} and provider {provider} not found")
                return domain[0]
        except Exception as e:
            logger.error(f"Error getting domain, {type} and {provider}: {e}")
            raise RuntimeError(f"Error retrieving domain: {e}") from e

    def get_reason_by_task_id(self, task_id: str) -> str:
        query = "SELECT reason_ FROM fed.tb_tasks WHERE id_ = %s;"
        params = (task_id,)

        try:
            with self.conn.cursor() as curs:
                logger.debug(f"Getting reason by task_id {task_id}")
                curs.execute(query, params)
                logger.info(f"Executed query: {query} with params: {params}")
                reason = curs.fetchone()
                if reason is None:
                    raise RuntimeError(f"Task {task_id} not found")
                return reason[0]
        except Exception as e:
            logger.error(f"Error getting reason for task_id {task_id}: {e}")
            raise RuntimeError(f"Error retrieving domain: {e}") from e
