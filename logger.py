import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logging.getLogger("paramiko").setLevel(logging.INFO)
logging.getLogger("sshtunnel").setLevel(logging.INFO)
logging.getLogger("urllib3").setLevel(logging.INFO)
logging.getLogger("py").setLevel(logging.ERROR)
logger = logging.getLogger(__name__)