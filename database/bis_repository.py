import psycopg2
from logger import logger


class BisRepository:

    def __init__(self, db_connection: psycopg2.connect):
        self.conn = db_connection

    def set_plug_db_function(self, query, func):
        pass

    def set_default_db_function(self, query, func):
        pass

    def set_info_fam_conv(self, ret: int, family: int,
                          convergence: int, gls: int):
        query = f'''
        -- DROP FUNCTION bis.info_fam_conv(out int4, in varchar, out int4, out int4, out int4);
        
        CREATE OR REPLACE FUNCTION bis.info_fam_conv(
        OUT "RETURN" integer, 
        ip_msisdn character varying, 
        OUT family integer, 
        OUT convergence integer, 
        OUT gls integer
        )
        RETURNS record
        LANGUAGE plpgsql
        AS $function$
        BEGIN
            "RETURN" := {ret};
            family := {family};
            convergence := {convergence};
            gls := {gls};
        END;
        $function$
        ;
        '''

        try:
            with self.conn.cursor() as curs:
                curs.execute(query)
                self.conn.commit()
                logger.info("info_fam_conv modified successfully")

        except Exception as e:
            logger.error(f"Failed to modify info_fam_conv: {e}")
            raise RuntimeError(f"Failed to modify info_fam_conv: {e}") from e

    def set_info_fam_conv_as_mono_mvno(self):
        pass
