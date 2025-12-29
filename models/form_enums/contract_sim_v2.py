from enum import Enum


class ContractSimV2Form(Enum):
    SIM_GOSUSLUGI = "SimGosuslugi"
    SIM_CHECK_CLIENT_DATA = "SimCheckClientData"
    SIM_ERROR_CHECK_CLIENT_DATA = "SimErrorCheckClientData"
    SIM_MSISDN_ICCID = "SimMsisdnIccid"
    SIM_CLIENT = "SimClient"
    SIM_DOCUMENT = "SimDocument"
    SIM_ADDRESS = "SimAddress"
    SIM_TARIFF = "SimTariff"
    SIM_WAITING_SIGNATURE = "SimWaitingSignature"
    SIM_EDIT_WAITING = "SimEditWaiting"
    SIM_EDIT_COMPLETE_SUCCESS = "SimEditCompleteSuccess"
    SIM_EDIT_COMPLETE_FAILURE = "SimEditCompleteFailure"
    SIM_WAITING_REGISTRATION = "SimWaitingRegistration"
    SIM_COMPLETE_SUCCESS = "SimCompleteSuccess"
    SIM_COMPLETE_FAILURE = "SimCompleteFailure"

