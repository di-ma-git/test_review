from enum import Enum


class SignDocumentsForm(Enum):
    SIGN_GOSKEY_ERROR = "SignGoskeyError"
    SIGN_GOSKEY_WAITING_STATUS_CHECK = "SignGoskeyWaitingStatusCheck"

