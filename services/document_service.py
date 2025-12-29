import allure

from common_api.archive_api import ArchiveAPIClient
from context import TestContext
from database.task_repository import TaskRepository
from logger import logger


class DocumentService:

    def __init__(self, context: TestContext, repository: TaskRepository, use_ssh: bool = False):
        self.context = context
        self.repository = repository
        self.use_ssh = use_ssh

    def download_and_attach_documents(self):
        task_id = self.context.get_param("task_id")
        try:
            doc_meta_data = self.repository.get_documents_meta_by_task_id(task_id)

            with ArchiveAPIClient(self.use_ssh) as arch_client:
                documents = arch_client.download_files(self.context.get_param("branch"), doc_meta_data)

            if not documents:
                allure.attach("No files to attach", name="warning", attachment_type=allure.attachment_type.TEXT)

            for name, content in documents.items():

                file_extension = name.split(".")[-1].lower()

                attachment_type = allure.attachment_type.TEXT

                if file_extension == 'pdf':
                    attachment_type = allure.attachment_type.PDF

                allure.attach(
                    content,
                    name=name,
                    attachment_type=attachment_type
                )
                logger.info(f"File {name} attached successfully")

        except Exception as e:
            logger.error(f"Error attaching documents for task_id {task_id}: {e}")
            allure.attach(f'Failed to attach documents: {str(e)}', name="attachment_error",
                          attachment_type=allure.attachment_type.TEXT)
