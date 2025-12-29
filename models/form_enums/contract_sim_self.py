from enum import Enum


class ContractSemSelfForm(Enum):
    CONTRACT_SIM_SELF_BEGINNING = "SimSelfBeginning"
    CONTRACT_SIM_SELF_GOSUSLUGI = "SimSelfGosuslugi"
    CONTRACT_SIM_SELF_CHECK_CLIENT_DATA = "SimSelfCheckClientData"
    CONTRACT_SIM_SELF_ERROR_CHECK_CLIENT_DATA = "SimSelfErrorCheckClientData"
    CONTRACT_SIM_SELF_CLIENT = "SimSelfClient"
    CONTRACT_SIM_SELF_ADDRESS = "SimSelfAddress"
    CONTRACT_SIM_SELF_MAIN_SIM = "SimSelfMainSimInformation"
    CONTRACT_SIM_SELF_CONFIRM_FAMILY = "SimSelfConfirmFamilyMembershipConsent"
    CONTRACT_SIM_SELF_MSISDN_ICCID = "SimSelfMsisdnIccid"
    CONTRACT_SIM_SELF_WAITING_SIGNATURE = "SimSelfWaitingSignature"
    CONTRACT_SIM_SELF_COMPLETE = "SimSelfComplete"

