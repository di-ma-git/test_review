import json

branch = "80"
account = "300300400500"
nationality = "RUS"
phone = "9333333331"


class Data_doc:
    DATA_ATTORNEY = [['CONTRACT', 'CRM_VOLGA_V2'], ['PAID_WORK_ACT', 'CRM_VOLGA_V2'], ['CONTRACT', 'CRM_SOUTH_V2'],
                     ['PAID_WORK_ACT', 'CRM_SOUTH_V2'], ['PAID_WORK_ACT', 'CRM_URAL_V2'],
                     ['CONTRACT', 'CRM_NORTH_WEST_V2'], ['CONVERGENT', 'CRM_NORTH_WEST_V2'],
                     ['CONTRACT_DZO', 'CRM_NORTH_WEST_V2'], ['PAID_WORK_ACT', 'CRM_NORTH_WEST_V2'],
                     ['PAID_WORK_ACT', 'CRM_FAR_EAST_V2'], ['PAID_WORK_ACT', 'CRM_SIBERIA_V2']]

    DATA_TEMPORARY_CERTIFICATE_AND_CO = [['PAID_WORK_ACT', 'CRM_VOLGA_V2'], ['CONTRACT', 'CRM_SOUTH_V2'],
                                         ['PAID_WORK_ACT', 'CRM_SOUTH_V2'],
                                         ['PAID_WORK_ACT', 'CRM_URAL_V2'], ['CONTRACT', 'CRM_NORTH_WEST_V2'],
                                         ['CONVERGENT', 'CRM_NORTH_WEST_V2'], ['CONTRACT_DZO', 'CRM_NORTH_WEST_V2'],
                                         ['PAID_WORK_ACT', 'CRM_NORTH_WEST_V2'], ['CONTRACT', 'CRM_FAR_EAST_V2'],
                                         ['PAID_WORK_ACT', 'CRM_FAR_EAST_V2'], ['PAID_WORK_ACT', 'CRM_SIBERIA_V2']]

    DATA_TEMPMILITARYID = [['PAID_WORK_ACT', 'CRM_VOLGA_V2'], ['CONTRACT', 'CRM_SOUTH_V2'],
                           ['PAID_WORK_ACT', 'CRM_SOUTH_V2'],
                           ['PAID_WORK_ACT', 'CRM_URAL_V2'],
                           ['PAID_WORK_ACT', 'CRM_NORTH_WEST_V2'], ['CONTRACT', 'CRM_FAR_EAST_V2'],
                           ['PAID_WORK_ACT', 'CRM_FAR_EAST_V2'], ['PAID_WORK_ACT', 'CRM_SIBERIA_V2']]

    DATA_PASSPORT_FOREIGNER = [['PAID_WORK_ACT', 'CRM_VOLGA_V2'], ['CONTRACT', 'CRM_SOUTH_V2'],
                               ['PAID_WORK_ACT', 'CRM_SOUTH_V2'],
                               ['PAID_WORK_ACT', 'CRM_URAL_V2'],
                               ['PAID_WORK_ACT', 'CRM_NORTH_WEST_V2'],
                               ['PAID_WORK_ACT', 'CRM_FAR_EAST_V2'], ['PAID_WORK_ACT', 'CRM_SIBERIA_V2']]


class MultipartFormData(object):
    "" "преобразование формата multipart / form-data" ""

    @staticmethod
    def format(data: dict, boundary: str = "----WebKitFormBoundary7MA4YWxkTrZu0gW", headers=None) -> str:
        if headers is None:
            headers = {}
        if "content-type" in headers:
            fd_val = str(headers.get("content-type", ""))
            if "boundary" in fd_val:
                boundary = fd_val.split(";")[1].strip().split("=")[1].strip()
            else:
                raise ValueError(
                    "Информация заголовка multipart/form-data неверна, проверьте, содержит ли ключ типа содержимого границу")

        if not isinstance(data, dict):
            raise TypeError("Ошибка параметра multipart/form-data, параметр данных должен иметь тип dict")

        json_str_template = '--{}\r\nContent-Disposition: form-data; name="{}"\r\nContent-Type: application/json\r\n\r\n{}\r\n'
        end_str = "--{}--".format(boundary)

        args_str = ""
        for key, value in data.items():
            json_value = json.dumps(value, ensure_ascii=False)
            args_str += json_str_template.format(boundary, key, json_value)

        args_str += end_str.format(boundary)
        return args_str.replace("\'", "\"")


class Data:
    data_renewal_v3 = {
        "data": {
            "type": "RENEWAL",
            "source": "CRM_URAL_V3",
            "branch": "38",
            "key": "300",
            "identificationParameter": "PHONE",
            "identificationValue": "9511111155",
            "content": {
                "contract": {
                    "account": "452020383464",
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "False",
                    "consentToUseSubscriberData": "False"
                },
                "client": {
                    "name": "Дмитрий",
                    "middleName": "Сергеевич",
                    "surname": "Мальцев",
                    "sex": "MALE",
                    "nationality": "RUS",
                    "inn": "",
                    "snils": "",
                    "codeWord": "ПРИВЕТ",
                    "phone": "9307066090",
                    "email": "maltsev.d@rt.ru"
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT",
                        "series": "8016",
                        "number": "123412",
                        "departmentCode": "020-010",
                        "placeOfIssue": "МВД Ленинского района",
                        "dateOfIssue": "26.11.2011",
                        "expirationDate": "26.11.2030",
                        "dateOfBirth": "26.05.1991",
                        "placeOfBirth": "г. Туапсе",
                        "readOnly": None
                    }
                ],
                "registrationAddress": {
                    "globalId": "18302401",
                    "zipCode": "363750",
                    "region": "Реньюэл Респ Северная Осетия - Алания, Моздокский р-н переоформление УРАЛ",
                    "town": "г Моздок",
                    "street": "ул Ленина",
                    "house": "18",
                    "corpus": "5",
                    "building": 1,
                    "flat": "31",
                    "suggestions": None,
                    "manual": False
                },
                "installationAddress": {
                    "globalId": "18302401",
                    "zipCode": "363750",
                    "region": "Респ Северная Осетия - Алания, Моздокский р-н",
                    "town": "г Моздок",
                    "street": "ул Тверская",
                    "house": "0000",
                    "corpus": "5",
                    "building": "1",
                    "flat": "23",
                    "suggestions": None,
                    "manual": False
                },
                "payment": {
                    "account": "318010548796",
                    "startPayment": 699,
                    "link": "https://lk.rt.ru/new/#payment",
                    "dateOfExpire": None,
                    "firstPaymentDays": 4
                },
                "equipment": {
                    "installmentTotalCost": None,
                    "rentGuaranteePlus": True,
                    "ownedGuaranteePlus": True,
                    "devices": [
                        {
                            "categoryName": "Умные устройства",
                            "transferTermName": "Продажа",
                            "deviceName": "Умная колонка",
                            "deviceSerialNumber": "564-as-963",
                            "deviceCondition": "новое",
                            "cost": 6000.0,
                            "promotionCost": 5000.0,
                            "promotionName": "Сдай старую колонку и получи скидку 1000р на покупку новой",
                            "regularPayment": 400,
                            "rentPeriod": None,
                            "promotionRegularPayment": None,
                            "promotionPeriod": None,
                            "installmentPeriod": 12,
                            "paymentTerms": "в рассрочку",
                            "firstPayment": 600,
                            "installmentPlan": None,
                            "firstPaymentDate": None,
                            "lastPaymentDate": None,
                            "guaranteePlusOneTimeCost": 1000.0,
                            "guaranteePlusMonthlyCost": None,
                            "guaranteePlusTemporary": False,
                            "guaranteePlusIndefinitely": 555
                        },
                        {
                            "categoryName": "Телевидение и интерактив",
                            "transferTermName": "Продажа",
                            "deviceName": "Приставка WINK",
                            "deviceSerialNumber": "963-dasa-257as-12",
                            "deviceCondition": "восст.",
                            "cost": 4000.5,
                            "promotionCost": None,
                            "promotionName": None,
                            "regularPayment": None,
                            "rentPeriod": None,
                            "promotionRegularPayment": None,
                            "promotionPeriod": None,
                            "installmentPeriod": None,
                            "paymentTerms": "единовременно",
                            "firstPayment": None,
                            "installmentPlan": None,
                            "firstPaymentDate": None,
                            "lastPaymentDate": None,
                            "guaranteePlusOneTimeCost": 1000.5,
                            "guaranteePlusMonthlyCost": None,
                            "guaranteePlusTemporary": True,
                            "guaranteePlusIndefinitely": False
                        },
                        {
                            "categoryName": "Интернет",
                            "transferTermName": "Аренда",
                            "deviceName": "wi-fi роутер",
                            "deviceSerialNumber": "147852369",
                            "deviceCondition": "восст.",
                            "cost": 9000,
                            "promotionCost": None,
                            "promotionName": "Всё для тебя. Скидка 50% на первые 2 года",
                            "regularPayment": 200,
                            "rentPeriod": "21.12.2028",
                            "promotionRegularPayment": 100,
                            "promotionPeriod": "21.12.2026",
                            "installmentPeriod": None,
                            "paymentTerms": None,
                            "firstPayment": None,
                            "installmentPlan": None,
                            "firstPaymentDate": None,
                            "lastPaymentDate": None,
                            "guaranteePlusOneTimeCost": None,
                            "guaranteePlusMonthlyCost": None,
                            "guaranteePlusTemporary": False,
                            "guaranteePlusIndefinitely": False
                        }
                    ]
                },
                "contractDocuments": [
                    {
                        "archiveParameters": {
                            "docType": "ACTEQUIPMENT",
                            "parameters": {
                                "clientName": "ПРОВЕРКА ОБОРУДОВАНИЯ ЕФД",
                                "serviceId": [
                                    {
                                        "name": "ШПД",
                                        "value": "3"
                                    },
                                    {
                                        "name": "IPTV",
                                        "value": "12"
                                    }
                                ],
                                "contractNumber": "9931682"
                            }
                        },
                        "blanks": [
                            "ANNEXEQUIPMENTOWNED",
                            "ANNEXEQUIPMENTRENT",
                            "ANNEXWORK"
                        ]
                    },
                    {
                        "archiveParameters": {
                            "docType": "ANNEXTOMAINCONTRACT",
                            "parameters": {
                                "clientName": "ПРОВЕРКА ОБОРУДОВАНИЯ ЕФД",
                                "serviceId": [
                                    {
                                        "name": "ШПД",
                                        "value": "3"
                                    },
                                    {
                                        "name": "IPTV",
                                        "value": "12"
                                    }
                                ],
                                "contractNumber": "9931682"
                            }
                        },
                        "blanks": [
                            "ANNEXSERVICE"
                        ]
                    },
                    {
                        "archiveParameters": {
                            "docType": "MAINCONTRACT",
                            "parameters": {
                                "clientName": "ПРОВЕРКА ОБОРУДОВАНИЯ ЕФД",
                                "serviceId": [
                                    {
                                        "name": "ШПД",
                                        "value": "3"
                                    },
                                    {
                                        "name": "IPTV",
                                        "value": "12"
                                    }
                                ],
                                "contractNumber": "9931682"
                            }
                        },
                        "blanks": [
                            "CONTRACT"
                        ]
                    }
                ]
            }
        }
    }

    data_wrapper = {
        "data": {
            "type": "SIGNING_DOCUMENTS_WRAPPER",
            "branch": "82",
            "source": "CRM_MOSCOW_V3",
            "key": "474",
            "identificationParameter": "PHONE",
            "identificationValue": "9013117197",
            "content": {
                "contract": {
                    "account": "452020383987"
                },
                "client": {
                    "name": "Дмитрий",
                    "middleName": "Сергеевич",
                    "surname": "Мальцев",
                    "nationality": "RUS",
                    "snils": "111-222-333 44",
                    "inn": "123456789012",
                    "phone": "9229612909",
                    "email": "maltsev.d@rt.ru"
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "series": "1814",
                        "number": "979498",
                        "placeOfIssue": "УМВД",
                        "dateOfIssue": "06.04.2015",
                        "dateOfBirth": "06.04.1999"
                    }
                ]
            }
        }
    }

    file_info_wrapper = {
        "fileInfo": {
            "info": [
                {
                    "fileType": "remotesite",
                    "idMrf": "2030260c-82a2-42e6-a394-9e50fcc17c31",
                    "path": "http://10.42.110.215:8759/ed-plug/file?id=maincontract.pdf"
                },
                {
                    "fileType": "remoteSiteAct",
                    "idMrf": "2030260c-82a2-42e6-a394-9e50fcc17c32",
                    "path": "http://10.42.110.215:8759/ed-plug/file?id=edodocs.pdf"
                }
            ]
        }
    }

    data_contract_efd_v3 = {
        "data": {
            "type": "",
            "source": "",
            "branch": branch,
            "key": "",
            "identificationParameter": "PHONE",
            "identificationValue": phone,
            "content": {
                "contract": {
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "True",
                    "consentToUseSubscriberData": "True",
                    "account": account,
                    "installerCode": "1234"
                },
                "client": {
                    "name": "Дмитрий",
                    "middleName": "Сергеевич",
                    "surname": "Мальцев",
                    "phone": "9993000299",
                    "sex": "MALE",
                    "email": "fed@rt.ru",
                    "nationality": nationality
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT",
                        "series": "1814",
                        "number": "979498",
                        "departmentCode": "760-014",
                        "placeOfIssue": "УМВД",
                        "placeOfBirth": "ЯМ",
                        "fullName": None,
                        "dateOfIssue": "06.04.2015",
                        "expirationDate": None,
                        "dateOfBirth": "03.12.1991",
                        "readOnly": [
                            "series",
                            "number"
                        ]
                    },
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "REPRESENTATIVE",
                        "series": "1818",
                        "number": "948426",
                        "departmentCode": "750-014",
                        "placeOfIssue": "УФМС",
                        "placeOfBirth": "Калининград",
                        "fullName": None,
                        "dateOfIssue": "03.12.2009",
                        "expirationDate": None,
                        "dateOfBirth": "04.05.1994",
                        "readOnly": [
                            "series",
                            "number"
                        ]
                    },
                    {
                        "type": "ATTORNEY",
                        "affiliation": "CLIENT",
                        "number": "№66А25",
                        "fullName": "Тютчев Дмитрий Сергеевич",
                        "dateOfIssue": "12.12.2023",
                        "readOnly": None
                    }
                ],
                "registrationAddress": {
                    "globalId": 4046576
                },
                "installationAddress": {
                    "globalId": 4046576
                },
                "wfm": {
                    "order": "2148312248"
                },
                "payment": {
                    "startPayment": 699.0,
                    "link": "https://lk.rt.ru/new/#payment",
                    "firstPaymentDays": 5
                },
                "equipment": {
                    "installmentTotalCost": 5,
                    "rentGuaranteePlus": True,
                    "ownedGuaranteePlus": True,
                    "devices": [
                        {
                            "categoryName": "Умные устройства",
                            "transferTermName": "Продажа",
                            "deviceName": "Умная колонка",
                            "deviceSerialNumber": "564-as-963",
                            "deviceCondition": "новое",
                            "cost": 6000.0,
                            "promotionCost": 5000.0,
                            "promotionName": "Сдай старую колонку и получи скидку 1000р на покупку новой",
                            "regularPayment": 400,
                            "installmentPeriod": 12,
                            "paymentTerms": "в рассрочку",
                            "firstPayment": 600,
                            "guaranteePlusOneTimeCost": 1000.0,
                            "guaranteePlusTemporary": False,
                            "guaranteePlusIndefinitely": 555
                        }
                    ]
                },
                "contractDocuments": [
                    {
                        "blanks": [
                            "CONTRACT",
                            "ANNEXSERVICE",
                            "ANNEXEQUIPMENTOWNED",
                            "ANNEXEQUIPMENTRENT"
                        ],
                        "archiveParameters": {
                            "docType": "EDOCONTRACT",
                            "parameters": {
                                "clientName": "Алексеев Дмитрий Сергеевич",
                                "serviceId": [
                                    {
                                        "name": "ШПД",
                                        "value": "3"
                                    }
                                ]
                            }
                        }
                    },
                    {
                        "blanks": [
                            "ANNEXWORK"
                        ],
                        "archiveParameters": {
                            "docType": "ACTOTHER",
                            "parameters": {
                                "clientName": "Алексеев Дмитрий Сергеевич",
                                "serviceId": [
                                    {
                                        "name": "Прочее",
                                        "value": "15"
                                    }
                                ]
                            }
                        }
                    }
                ]
            }
        }
    }

    data_convergent_self_v3 = {
        "data": {
            "type": "",
            "source": "",
            "provider": "",
            "product": "",
            "branch": branch,
            "key": "",
            "identificationParameter": "PHONE",
            "identificationValue": phone,
            "content": {
                "contract": {
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "True",
                    "consentToUseSubscriberData": "True",
                    "account": account
                },
                "client": {
                    "name": "АЛЕКСАНДР",
                    "middleName": "ВЛАДИМИРОВИЧ",
                    "surname": "ДУБРОВСКИЙ",
                    "nationality": "RUS",
                    "sex": "MALE",
                    "phone": "9038275449",
                    "snils": "111-111-112 55",
                    "inn": "123456789154"
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT",
                        "series": "5711",
                        "number": "802400"
                    }],
                "registrationAddress": {
                    "globalId": 4046576
                },
                "installationAddress": {
                    "globalId": 4046576
                },
                "payment": None,
                "wfm": {
                    "order": "2148312248"
                }

            }
        }
    }

    data_convergent_crm_v3 = {
        "data": {
            "type": "",
            "source": "",
            "branch": branch,
            "key": "",
            "identificationParameter": "PHONE",
            "identificationValue": phone,
            "content": {
                "contract": {
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "True",
                    "consentToUseSubscriberData": "True",
                    "account": account,
                    "installerCode": "123456",
                    "contractDate": "12.07.2024",
                    "contractNumber": "123412"

                },
                "client": {
                    "phone": "9993000299",
                    "sex": "FEMALE",
                    "email": "olga.y.belova@volga.rt.ru",
                    "nationality": ""
                },
                "registrationAddress": {
                    "globalId": 4046576
                },
                "installationAddress": {
                    "globalId": 4046576
                },
                "transfer": {
                    "totalCost": "",
                    "transferredEquipments": [
                        {
                            "equipmentName": "AQ",
                            "equipmentSerialNumber": "564",
                            "equipmentMacAddress": "f5.454.323.456.35",
                            "equipmentCondition": "new",
                            "equipmentPrice": "0",
                            "installment": {
                                "firstPayment": "0",
                                "installmentTerm": "3",
                                "installmentPlan": "new plan",
                                "regularPayment": "555.99",
                                "firstPaymentDate": "25.07.2024",
                                "lastPaymentDate": "28.07.2024"
                            }
                        }
                    ]
                }
            }
        }
    }

    data_contract_sim_self_v3 = {
        "data": {
            "type": "",
            "source": "",
            "branch": branch,
            "key": "",
            "identificationParameter": "PHONE",
            "identificationValue": phone,
            "content": {
                "contract": {
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "True",
                    "consentToUseSubscriberData": "True",
                    "installerCode": "123456"
                },
                "client": {
                    "phone": "9993000299",
                    "sex": "FEMALE",
                    "email": "olga.y.belova@volga.rt.ru",
                    "nationality": nationality
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT"
                    }],
                "registrationAddress": {
                    "globalId": 4046576
                },
                "installationAddress": {
                    "globalId": 4046576
                },
                "wfm": {
                    "order": 2148312248
                }

            }
        }
    }

    data_contract_fvno = {
        "data": {
            "type": "CONTRACT_FVNO",
            "branch": "36",
            "source": "CRM_URAL_V2",
            "key": "441",
            "provider": "TINKOFF",
            "product": "ANY_PRODUCT",
            "identificationParameter": "PHONE",
            "identificationValue": "9023111180",
            "content": {
                "signature": {
                    "oid": "565651032465233533"
                },
                "meta": [
                    {
                        "fields": [
                            "client.sex"
                        ],
                        "modifiers": [
                            "READ_ONLY"
                        ]
                    }
                ],
                "contract": {
                    "account": "452020383464",
                    "paymentMethod": "CREDIT",
                    "deliveryMethodElk": True,
                    "deliveryMethodEmail": False,
                    "deliveryMethodPost": False,
                    "consentToReceiveAdvertising": True,
                    "consentToSmsInform": False,
                    "consentToUseSubscriberData": True,
                    "consentToDigitalContract": False,
                    "consentToThirdParty": False,
                    "consentToUseConfidantData": False,
                    "installerCode": "1234",
                    "contractNumber": "",
                    "contractDate": None
                },
                "client": {
                    "name": "Дмитрий",
                    "middleName": "Сергеевич",
                    "surname": "Мальцев",
                    "sex": "MALE",
                    "nationality": "RUS",
                    "inn": "",
                    "codeWord": "ПОКА",
                    "phone": "9229612909",
                    "email": "maltsev.d@rt.ru",
                    "beneficiary": False,
                    "publicOfficial": False
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT",
                        "series": "1814",
                        "number": "979498",
                        "departmentCode": "760-014",
                        "placeOfIssue": "УМВД",
                        "placeOfBirth": "г. Нижний Новгород",
                        "fullName": None,
                        "dateOfIssue": "06.04.2015",
                        "expirationDate": None,
                        "dateOfBirth": "03.12.1991",
                        "readOnly": [
                            "series",
                            "number"
                        ]
                    }
                ],
                "registrationAddress": {
                    "globalId": "1234567",
                    "zipCode": "363750",
                    "region": "Респ Северная Осетия - Алания, Моздокский р-н",
                    "town": "г Моздок",
                    "street": "ул Ленина",
                    "house": "д 18",
                    "corpus": "",
                    "building": "",
                    "flat": "31",
                    "suggestions": None,
                    "manual": False
                },
                "installationAddress": {
                    "globalId": "18302401",
                    "zipCode": "363750",
                    "region": "Респ Северная Осетия - Алания, Моздокский р-н ЮГ В3",
                    "town": "г Моздок",
                    "street": "ул Ленина",
                    "house": "д 18",
                    "corpus": "",
                    "building": "",
                    "flat": "23",
                    "suggestions": None,
                    "manual": False
                },
                "invoiceAddress": None,
                "wfm": {
                    "order": "7018863326",
                    "equipments": [
                        {
                            "requirementId": "oss#477775857wfm",
                            "cpeOrderId": None,
                            "equipmentName": "Терминал оптический линейный TS-1001GF RJ45wfmm",
                            "modelName": "Терминал оптический линейный TS-1001GF RJ45wfmmm",
                            "nomenclatureCode": "066.5600.Q416",
                            "categoryName": "ONT",
                            "serialNumber": "545253522448283B",
                            "usedOption": "новое",
                            "transferTermName": "",
                            "usedState": "Новое",
                            "price": None,
                            "warrantyEndDate": None,
                            "promotionCost": None,
                            "promotionName": None,
                            "regularPayment": None,
                            "rentPeriod": None,
                            "promotionRegularPayment": None,
                            "promotionPeriod": None,
                            "installmentPeriod": None,
                            "paymentTerms": None,
                            "firstPayment": None,
                            "installmentPlan": None,
                            "firstPaymentDate": None,
                            "lastPaymentDate": None,
                            "guaranteePlusOneTimeCost": None,
                            "guaranteePlusMonthlyCost": None,
                            "guaranteePlusIndefinitely": False,
                            "guaranteePlusTemporary": False
                        }
                    ]
                },
                "payment": {
                    "startPayment": 699.0,
                    "link": "https://lk.rt.ru/new/#payment",
                    "dateOfExpire": None,
                    "account": "268945623493"
                }
            }
        }
    }

    data_contract = {
        "data": {
            "type": "CONTRACT",
            "source": "CRM_FAR_EAST_V2",
            "branch": "1110",
            "key": "210",
            "identificationParameter": "PHONE",
            "identificationValue": "9011103118",
            "content": {
                "contract": {
                    "account": "452020383464",
                    "paymentMethod": "CREDIT",
                    "deliveryMethod": "EMAIL",
                    "consentToReceiveAdvertising": "True",
                    "consentToSmsInform": "False",
                    "consentToUseSubscriberData": "False",
                    "installerCode": "1234"
                },
                "client": {
                    "name": "Дмитрий",
                    "middleName": "Сергеевич",
                    "surname": "Мальцев",
                    "sex": "MALE",
                    "nationality": "RUS",
                    "inn": "",
                    "snils": "",
                    "codeWord": "ПОКА",
                    "phone": "9229612909",
                    "email": "maltsev.d@rt.ru"
                },
                "documents": [
                    {
                        "type": "PASSPORT_RU",
                        "affiliation": "CLIENT",
                        "fullName": None,
                        "series": "8019",
                        "number": "111111",
                        "departmentCode": "020-010",
                        "placeOfIssue": "УФМС Кировской обл.",
                        "dateOfIssue": "20.01.2016",
                        "expirationdate": "20.01.2030",
                        "dateOfBirth": "03.01.1962",
                        "placeOfBirth": "тест",
                        "readOnly": [
                            "all"
                        ]
                    }
                ],
                "registrationAddress": {
                    "globalId": "18302401",
                    "zipCode": "610088",
                    "region": "КИровская область",
                    "town": "г Киров",
                    "street": "ул Ленина",
                    "house": "18",
                    "corpus": "5",
                    "building": 1,
                    "flat": "31",
                    "suggestions": None,
                    "manual": False
                },
                "installationAddress": {
                    "globalId": "18302401",
                    "zipCode": "363750",
                    "region": "Респ Северная Осетия - Алания, Моздокский р-н ДАЛЬНИЙ ВОСТОК",
                    "town": "г Моздок",
                    "street": "ул Тверская",
                    "house": "0000",
                    "corpus": "5",
                    "building": "1",
                    "flat": "23 иностр",
                    "suggestions": None,
                    "manual": False
                },
                "payment": {
                    "account": "318010548796",
                    "startPayment": 699,
                    "link": "https://lk.rt.ru/new/#payment",
                    "dateOfExpire": None
                },
                "wfm": {
                    "order": 1291320704,
                    "equipments": [
                        {
                            "requirementId": "145171356",
                            "equipmentName": "Wink",
                            "categoryName": "ТВ-приставка Стандарт",
                            "serialNumber": 8970120455900600000,
                            "cpeOrderId": "145171354",
                            "ModelName": "Wink",
                            "nomenclatureCode": None,
                            "usedOption": "ANY",
                            "transferTermName": "Аренда (ЕПК)",
                            "usedState": "Любой",
                            "price": None,
                            "warrantyEndDate": None
                        },
                        {
                            "requirementId": "145171353",
                            "equipmentName": "TP-Link TL-WR841N",
                            "categoryName": "PON Медиум (Оптический модем с опцией WI-FI) (Medium) двухдиапазонный",
                            "serialNumber": 2370120444900601000,
                            "cpeOrderId": "145171351",
                            "ModelName": "TP-Link TL-WR841N",
                            "nomenclatureCode": None,
                            "usedOption": "ANY",
                            "transferTermName": "Аренда (ЕПК)",
                            "usedState": "Любой",
                            "price": None,
                            "warrantyEndDate": None
                        }
                    ]
                },
                "transfer": {
                    "totalCost": 0,
                    "transferredEquipments": [
                        {
                            "equipmentName": "Умная колонка тест 1",
                            "equipmentSerialNumber": "564",
                            "equipmentMacAddress": "f5.454.323.456.35",
                            "equipmentCondition": "new",
                            "equipmentPrice": 0,
                            "installment": {
                                "firstPayment": 0,
                                "installmentTerm": 3,
                                "installmentPlan": "новый план",
                                "regularPayment": 555.99,
                                "firstPaymentDate": "02.12.2026",
                                "lastPaymentDate": "28.10.2027"
                            }
                        },
                        {
                            "equipmentName": "Умная колонка тест 2",
                            "equipmentSerialNumber": "564",
                            "equipmentMacAddress": "f5.454.323.456.35",
                            "equipmentCondition": "new",
                            "equipmentPrice": 0,
                            "installment": {
                                "firstPayment": 0,
                                "installmentTerm": 3,
                                "installmentPlan": "новый план",
                                "regularPayment": 555.99,
                                "firstPaymentDate": "02.12.2026",
                                "lastPaymentDate": "28.10.2027"
                            }
                        },
                        {
                            "equipmentName": "Умная колонка тест 3",
                            "equipmentSerialNumber": "564",
                            "equipmentMacAddress": "f5.454.323.456.35",
                            "equipmentCondition": "new",
                            "equipmentPrice": 0,
                            "installment": {
                                "firstPayment": 0,
                                "installmentTerm": 3,
                                "installmentPlan": "новый план",
                                "regularPayment": 555.99,
                                "firstPaymentDate": "02.12.2026",
                                "lastPaymentDate": "28.10.2027"
                            }
                        }
                    ]
                }
            }
        }
    }

    headers_multipart_form_data = {
        'Authorization': 'Basic ZWRfcWFfdGVzdDpDZTFCJFRNc1ZFaU0=',
        'User-Agent': 'PostmanRuntime/7.23.0',
        'Accept': '*/*',
        'Cache-Control': 'no-cache',
        'Postman-Token': 'f6b7900a-c687-405d-a3f6-5467018c736b',
        'Host': 'devapi.ed.rt.ru',
        'Content-Type': 'multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cookie': 'JSESSIONID=4476582DF6A963142434BCDCF3AACCE1',
        'Content-Length': '470',
        'Connection': 'keep-alive'
    }

    headers_application_json = {
        'Authorization': 'Basic ZWRfcWFfdGVzdDpDZTFCJFRNc1ZFaU0=',
        'User-Agent': 'PostmanRuntime/7.23.0',
        'Accept': '*/*',
        'Cache-Control': 'no-cache',
        'Postman-Token': 'f6b7900a-c687-405d-a3f6-5467018c736b',
        'Host': 'devapi.ed.rt.ru',
        'Content-Type': 'application/json',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cookie': 'JSESSIONID=4476582DF6A963142434BCDCF3AACCE1',
        'Content-Length': '470',
        'Connection': 'keep-alive'
    }

    headers_authorization_only = {
        'Authorization': 'Basic ZWRfdXJhbF90ZXN0OmJ+VHkzYXRub2d7V3hEayM='
    }

    headers = {
        'Authorization': 'Basic ZWRfcWFfdGVzdDpDZTFCJFRNc1ZFaU0=',
        'User-Agent': 'PostmanRuntime/7.23.0',
        'Accept': '*/*',
        'Cache-Control': 'no-cache',
        'Postman-Token': 'f6b7900a-c687-405d-a3f6-5467018c736b',
        'Host': 'devapi.ed.rt.ru',
        'Content-Type': 'multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cookie': 'JSESSIONID=4476582DF6A963142434BCDCF3AACCE1',
        'Content-Length': '470',
        'Connection': 'keep-alive'
    }

    headers2 = {
        'Authorization': 'Basic ZWRfcWFfdGVzdDpDZTFCJFRNc1ZFaU0=',
        'User-Agent': 'PostmanRuntime/7.23.0',
        'Accept': '*/*',
        'Cache-Control': 'no-cache',
        'Postman-Token': 'f6b7900a-c687-405d-a3f6-5467018c736b',
        'Host': 'devapi.ed.rt.ru',
        'Content-Type': 'application/json',
        'Accept-Encoding': 'gzip, deflate, br',
        'Cookie': 'JSESSIONID=4476582DF6A963142434BCDCF3AACCE1',
        'Content-Length': '470',
        'Connection': 'keep-alive'
    }

    headers1 = {
        'Authorization': 'Basic ZWRfcWFfdGVzdDpDZTFCJFRNc1ZFaU0='
    }

    headers_front = {

    }

    # headers_front = {
    #     "Accept-Charset": "utf-8",
    #     'Accept': 'application/json; charset=utf-8',
    #     'Accept-Encoding': 'gzip, deflate, br',
    #     'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    #     'Connection': 'keep-alive',
    #     'Content-Type': 'application/json',
    #     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    #
    # }
