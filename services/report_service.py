import subprocess
from pathlib import Path

from config import report_notification_config
from logger import logger


class ReportServiceRemote:

    def __init__(self):
        self.results_dir = Path(report_notification_config.allure_results_dir)
        self.report_dir = Path(report_notification_config.allure_report_dir)
        self.target_remote_path = report_notification_config.remote_report_path
        self.user = report_notification_config.remote_server_user
        self.remote_server = report_notification_config.remote_server_host_ip

    def generate_report(self) -> bool:

        try:

            if not self.results_dir.exists():
                logger.error(f"Dir {self.results_dir} does not exist")
                return False

            subprocess.run([
                r'C:\Users\ksadmrizp-09366\AppData\Local\allure-2.33.0\bin\allure.bat',
                'generate', str(self.results_dir),
                '-o', str(self.report_dir),
                '--clean'
            ], capture_output=True, text=True, check=True)

            logger.info("Report generated successfully")
            return True

        except subprocess.CalledProcessError as e:
            logger.error(f"Copy report error {e.stderr}")
            return False
        except Exception as e:
            logger.error(f"Report generate error {e}")
            return False

    def deploy_report(self) -> bool:

        try:
            if not self.report_dir.exists():
                logger.error(f"Dir {self.report_dir} does not exist")
                return False

            logger.info("Cleanup remote dir ...")
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\ssh.exe',
                f'{self.user}@{self.remote_server}',
                f'rm -rf {self.target_remote_path}/*'
            ], capture_output=True, text=True, check=True)

            archive_name = "allure-report.tar"

            logger.info("Creating archive report...")
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\tar.exe', '-cf', archive_name,
                '-C', str(self.report_dir.parent),
                self.report_dir.name
            ], check=True, capture_output=True, text=True)
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\gzip.exe', '-f', archive_name
            ], check=True, capture_output=True, text=True)

            archive_name = "allure-report.tar.gz"

            logger.info("Copy report to remote dir ...")
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\scp.exe', archive_name,
                f"{self.user}@{self.remote_server}:{self.target_remote_path}"
            ], capture_output=True, text=True, check=True)

            logger.info("Unpacking remote report ...")
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\ssh.exe',
                f'{self.user}@{self.remote_server}',
                f'cd {self.target_remote_path} && tar -xzf {archive_name}'
            ], shell=True, capture_output=True, text=True, check=True)

            logger.info("Cleanup archives ...")
            Path(archive_name).unlink(missing_ok=True)
            # cleanup_remote_cmd = f"ssh {self.user}@{self.remote_server} 'rm -f {self.target_remote_path}/{archive_name}'"
            subprocess.run([
                r'C:\Program Files\Git\usr\bin\ssh.exe',
                f'{self.user}@{self.remote_server}',
                f'rm -f {self.target_remote_path}/{archive_name}'
            ], capture_output=True, text=True, check=True)

            logger.info(f"Report deployed successfully {self.remote_server}")
            return True

        except subprocess.CalledProcessError as e:
            logger.error(f"Deploy report error {e.stderr}")
            return False

        except Exception as e:
            logger.error(f"Report deploy error {e}")
            return False


class ReportServiceLocal:

    def __init__(self):
        self.results_dir = Path(report_notification_config.allure_results_dir)
        self.report_dir = Path(report_notification_config.allure_report_dir)
        self.target_path = report_notification_config.remote_report_path
        self.user = report_notification_config.remote_server_user
        self.test_id = report_notification_config.test_id

    def generate_report(self) -> bool:
        try:

            if not self.results_dir.exists():
                logger.error(f"Dir {self.results_dir}/{self.test_id} does not exist")
                return False

            subprocess.run([
                'allure',
                'generate', f'{self.results_dir}/{self.test_id}',
                '-o', f'{self.report_dir}/{self.test_id}',
                '--clean'
            ], capture_output=True, text=True, check=True)

            logger.info("Report generated successfully")
            return True

        except subprocess.CalledProcessError as e:
            logger.error(f"Copy report error {e.stderr}")
            return False
        except Exception as e:
            logger.error(f"Report generate error {e}")
            return False


    def deploy_report(self) -> bool:

        try:
            if not self.report_dir.exists():
                logger.error(f"Dir {self.report_dir}/{self.test_id} does not exist")
                # self.report_dir.mkdir(parents=True, exist_ok=True)
                return False

            logger.info("Cleanup local report dir ...")
            subprocess.run([
                'sudo', '-u', self.user,
                'rm', '-rf', f'{self.target_path}/*'
            ], capture_output=True, text=True, check=True)

            archive_name = "allure-report.tar"

            logger.info("Creating archive report...")
            subprocess.run([
                'tar', '-cf', archive_name,
                '-C', str(self.report_dir.parent),
                self.report_dir.name
            ], check=True, capture_output=True, text=True)
            subprocess.run([
                'gzip', '-f', archive_name
            ], check=True, capture_output=True, text=True)

            archive_name = "allure-report.tar.gz"

            logger.info("Copy report to local dir ...")
            subprocess.run([
                'sudo', '-u', self.user,
                'cp', archive_name,
                f"{self.target_path}"
            ], capture_output=True, text=True, check=True)

            logger.info("Unpacking remote report ...")
            subprocess.run([
                'sudo', '-u', self.user,
                'bash', '-c',
                f'cd {self.target_path} && tar -xzf {archive_name}'
            ], capture_output=True, text=True, check=True)

            logger.info("Cleanup archives ...")
            Path(archive_name).unlink(missing_ok=True)
            subprocess.run([
                'sudo', '-u', self.user,
                'rm', '-f', f'{self.target_path}/{archive_name}'
            ], capture_output=True, text=True, check=True)

            logger.info(f"Report deployed successfully {self.target_path}")
            return True

        except subprocess.CalledProcessError as e:
            logger.error(f"Deploy report error {e.stderr}")
            logger.error(f"Command that failed: {e.cmd}")
            logger.error(f"Return code: {e.returncode}")
            return False

        except Exception as e:
            logger.error(f"Report deploy error {e}")
            return False
