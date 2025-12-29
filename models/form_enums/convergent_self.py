from enum import Enum


class ConvergentSelfForm(Enum):
    CONVERGENT_SELF_BEGINNING = "ConvergentBeginning"
    CONVERGENT_SELF_GOSUSLUGI = "ConvergentGosuslugi"
    CONVERGENT_SELF_CHECK_CLIENT_DATA = "ConvergentCheckClientData"
    CONVERGENT_SELF_ERROR_CHECK_CLIENT_DATA = "ConvergentErrorCheckClientData"
    CONVERGENT_SELF_CLIENT = "ConvergentClient"
    CONVERGENT_SELF_DOCUMENT = "ConvergentDocument"
    CONVERGENT_SELF_ADDRESS = "ConvergentAddress"
    CONVERGENT_SELF_MSISDN_ICCID = "ConvergentMsisdnIccid"
    CONVERGENT_SELF_DELIVERY = "ConvergentDelivery"
    CONVERGENT_SELF_EMAIL_CONFIRM = "ConvergentEmailConfirm"
    CONVERGENT_SELF_WAITING_SIGNATURE = "ConvergentWaitingSignature"
    CONVERGENT_SELF_COMPLETE = "ConvergentComplete"

