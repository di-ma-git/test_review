from enum import Enum


class EFDForm(Enum):
    EFD_BEGINNING = "UniformBeginning"
    EFD_PRICE_LIST = "UniformPriceList"
    EFD_OFFER = "UniformOffer"
    EFD_CLIENT = "UniformClient"
    EFD_EMAIL_CONFIRM = "UniformEmailConfirm"
    EFD_DELIVERY = "UniformDelivery"
    EFD_ADDRESS = "UniformAddress"
    EFD_TEXT_PREVIEW = "UniformTextPreview"
    EFD_EQUIPMENT = "UniformEquipment"
    EFD_GENERATE_ERROR = "UniformGenerateError"
    EFD_WAITING = "UniformWaiting"
    EFD_PDF_PREVIEW = "UniformPdfPreview"
    EFD_EMPLOYEE_CONFIRM = "UniformEmployeeConfirm"
    EFD_SIGNATURE = "UniformSignature"
    EFD_COMPLETE = "UniformComplete"
