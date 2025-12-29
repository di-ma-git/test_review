from enum import Enum


class MnpCrm(Enum):
    MNP_CRM_OFFER = "MnpOffer"
    MNP_CRM_MSISDN_MVNO = "MnpMsisdnMVNO"
    MNP_CRM_MSISDN_MVNO_CONFIRM = "MnpMsisdnMVNOConfirm"
    MNP_CRM_CLIENT_INFO = "MnpClientInfo"
    MNP_CRM_WAITING = "MnpWaiting"
    MNP_CRM_GENERATE_ERROR = "MnpGenerateError"
    MNP_CRM_PDF_PREVIEW = "MnpPdfPreview"
    MNP_CRM_EMPLOYEE_CONFIRM = "MnpEmployeeConfirm"
    MNP_CRM_SIGNATURE = "MnpSignature"
    MNP_CRM_COMPLETE_SUCCESS = "MnpCompleteSuccess"


class MnpSimV2(Enum):
    MNP_SIM_V2_CLIENT = "MnpClient"
    MNP_SIM_V2_DOCUMENT = "MnpDocument"
    MNP_SIM_V2_ADDRESS = "MnpAddress"
    MNP_SIM_V2_MSISDN_MVNO = "MnpMsisdnMVNO"
    MNP_SIM_V2_MSISDN_MVNO_CONFIRM = "MnpMsisdnMVNOConfirm"
    MNP_SIM_V2_WAITING_SIGNATURE = "MnpWaitingSignature"
    MNP_SIM_V2_COMPLETE_SUCCESS = "MnpCompleteSuccess"
