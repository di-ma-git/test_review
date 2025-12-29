poc = {"poc": {"ProductOffering": [
    {"id": 416589274864, "instId": "1424187153", "name": "Технологический_Основное (Моно ИТВ) (B2C Волга)",
     "groups": [], "isAdditional": False, "isBundle": True, "isSellable": True, "version": "1.4", "action": "add",
     "status": "ACTIVE", "address": {"id": 5202114, "type": "ORPON"}, "bundledProductOffering": [
        {"id": 416099602586, "instId": "-1875946579", "name": "2 play ИТВ Основные пакеты 2021 (B2C Волга)",
         "isAdditional": True, "isSellable": False, "version": "1.2", "action": "add", "properties": [{
            "propertyReference": {
                "codeName": "IS_PACKAGE",
                "valueType": "BOOLEAN",
                "id": 4068345243,
                "name": "Пакетное ПП",
                "isList": True,
                "propertyType": [
                    "COMM",
                    "CommercialOrder"]},
            "action": "add",
            "values": [{
                "value": "False",
                "action": "add"}]},
            {
                "propertyReference": {
                    "codeName": "SHORT_BUSINESS_NAME",
                    "valueType": "STRING",
                    "id": 5078853807,
                    "name": "Краткое коммерческое наименование",
                    "isList": True,
                    "propertyType": [
                        "TECH",
                        "CFS",
                        "COMM",
                        "PRICE",
                        "CommercialOrder"]},
                "action": "add",
                "values": [{
                    "value": "Основные пакеты ТВ",
                    "action": "add"}]},
            {
                "propertyReference": {
                    "codeName": "Packages_types",
                    "valueType": "STRING",
                    "id": 369681212956,
                    "name": "Пакет услуг",
                    "isList": True,
                    "propertyType": [
                        "COMM"],
                    "reference": "PACKAGES"},
                "action": "add",
                "values": [{
                    "value": "ТВ",
                    "valueCode": "IPTV",
                    "id": 369680923174,
                    "action": "add"}]},
            {
                "propertyReference": {
                    "codeName": "Exclude_from_ETL",
                    "valueType": "BOOLEAN",
                    "id": 414789588235,
                    "name": "Исключать из расчета для ТП МПЗ",
                    "isList": True,
                    "propertyType": [
                        "COMM",
                        "PRICE"]},
                "action": "add",
                "values": [{
                    "value": "False",
                    "action": "add"}]}],
         "products": [{"codeName": "IPTV", "name": "IPTV", "id": 3150187060, "parentId": 3150187055}], "totalPrices": [
            {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
             "price": {"currencyCode": "RUB", "dutyFreeAmount": 233.33, "taxIncludeAmount": 280}}]},
        {"id": 416605264426, "instId": "-2003285682",
         "name": "Для технологического_Доступ к моно услуге ИТВ_2021 (B2C Волга)", "isAdditional": True,
         "isSellable": False, "version": "1.1", "action": "add", "properties": [{"propertyReference": {
            "codeName": "SHORT_BUSINESS_NAME", "valueType": "STRING", "id": 5078853807,
            "name": "Краткое коммерческое наименование", "isList": True,
            "propertyType": ["TECH", "CFS", "COMM", "PRICE", "CommercialOrder"]}, "action": "add", "values": [
            {"value": "Организация доступа к Интерактивному ТВ", "action": "add"}]}],
         "products": [{"codeName": "IPTV", "name": "IPTV", "id": 3150187060, "parentId": 3150187055}], "totalPrices": [
            {"priceType": "ONE_TIME", "price": {"currencyCode": "RUB", "dutyFreeAmount": 0, "taxIncludeAmount": 0}}]},
        {"id": 416627107864, "instId": "-2011004999", "name": "Для технологического ТП_ИТВ доп.услуги 2021 (B2C Волга)",
         "isAdditional": True, "isSellable": False, "version": "1.0", "action": "add", "properties": [{
            "propertyReference": {
                "codeName": "Packages_types",
                "valueType": "STRING",
                "id": 369681212956,
                "name": "Пакет услуг",
                "isList": True,
                "propertyType": [
                    "COMM"],
                "reference": "PACKAGES"},
            "action": "add",
            "values": [{
                "value": "ТВ",
                "valueCode": "IPTV",
                "id": 369680923174,
                "action": "add"}]},
            {
                "propertyReference": {
                    "codeName": "IS_PACKAGE",
                    "valueType": "BOOLEAN",
                    "id": 4068345243,
                    "name": "Пакетное ПП",
                    "isList": True,
                    "propertyType": [
                        "COMM",
                        "CommercialOrder"]},
                "action": "add",
                "values": [{
                    "value": "False",
                    "action": "add"}]},
            {
                "propertyReference": {
                    "codeName": "SHORT_BUSINESS_NAME",
                    "valueType": "STRING",
                    "id": 5078853807,
                    "name": "Краткое коммерческое наименование",
                    "isList": True,
                    "propertyType": [
                        "TECH",
                        "CFS",
                        "COMM",
                        "PRICE",
                        "CommercialOrder"]},
                "action": "add",
                "values": [{
                    "value": "Дополнительные услуги ТВ",
                    "action": "add"}]}],
         "products": [{"codeName": "IPTV", "name": "IPTV", "id": 3150187060, "parentId": 3150187055}], "totalPrices": [
            {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0.83, "taxIncludeAmount": 1}}]}], "properties": [{
        "propertyReference": {
            "codeName": "Description_short",
            "valueType": "STRING",
            "id": 5080116627,
            "name": "Краткое коммерческое описание",
            "isList": True,
            "propertyType": [
                "TECH",
                "COMM",
                "PRICE"]},
        "action": "add",
        "values": [
            {
                "value": "Интерактивное ТВ",
                "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "Packages_types",
                "valueType": "STRING",
                "id": 369681212956,
                "name": "Пакет услуг",
                "isList": True,
                "propertyType": [
                    "COMM"],
                "reference": "PACKAGES"},
            "action": "add",
            "values": [
                {
                    "value": "ТВ",
                    "valueCode": "IPTV",
                    "id": 369680923174,
                    "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "SIGN_TARGET_STRUCTURE",
                "valueType": "BOOLEAN",
                "id": 392896839590,
                "name": "Признак целевой структуры ПП RT.RU",
                "isList": True,
                "propertyType": [
                    "COMM"]},
            "action": "add",
            "values": [
                {
                    "value": "True",
                    "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "SHORT_BUSINESS_NAME",
                "valueType": "STRING",
                "id": 5078853807,
                "name": "Краткое коммерческое наименование",
                "isList": True,
                "propertyType": [
                    "TECH",
                    "CFS",
                    "COMM",
                    "PRICE",
                    "CommercialOrder"]},
            "action": "add",
            "values": [
                {
                    "value": "Телевидение",
                    "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "TECHNOLOGICAL_PP",
                "valueType": "BOOLEAN",
                "id": 416402024734,
                "name": "Технологическое ПП",
                "isList": True,
                "propertyType": [
                    "COMM"]},
            "action": "add",
            "values": [
                {
                    "value": "True",
                    "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "DISTRIBUTION_CHANNEL",
                "valueType": "STRING",
                "id": 201808909173,
                "name": "Канал продаж",
                "isList": True,
                "propertyType": [
                    "TECH",
                    "COMM",
                    "CommercialOrder",
                    "notToFilterProfileOptions"],
                "reference": "DISTRIBUTION_CHANNELS"},
            "action": "add",
            "values": [
                {
                    "value": "НПП ИТМ Ульяновск",
                    "valueCode": "145",
                    "id": 419771251278,
                    "action": "add"},
                {
                    "value": "НПП АП ТБ Офис",
                    "valueCode": "156",
                    "id": 419771263908,
                    "action": "add"},
                {
                    "value": "НПП СРС",
                    "valueCode": "159",
                    "id": 419771264438,
                    "action": "add"},
                {
                    "value": "ИТМ Лидогенерация",
                    "valueCode": "139",
                    "id": 419771251156,
                    "action": "add"},
                {
                    "value": "НПП АП ЮЛ",
                    "valueCode": "155",
                    "id": 419771251894,
                    "action": "add"},
                {
                    "value": "АП ЮЛ",
                    "valueCode": "52",
                    "id": 16595140797,
                    "action": "add"},
                {
                    "value": "НПП Сайт Ростелеком",
                    "valueCode": "150",
                    "id": 419771251372,
                    "action": "add"},
                {
                    "value": "НПП АП ТБ Выезд",
                    "valueCode": "157",
                    "id": 419771263950,
                    "action": "add"},
                {
                    "value": "Активные продажи",
                    "valueCode": "45",
                    "id": 3146686218,
                    "action": "add"},
                {
                    "value": "НПП Дилеры лок.",
                    "valueCode": "162",
                    "id": 419771264560,
                    "action": "add"},
                {
                    "value": "НПП ВТМ ЦК",
                    "valueCode": "146",
                    "id": 419771251288,
                    "action": "add"},
                {
                    "value": "Дилеры фед.",
                    "valueCode": "68",
                    "id": 16646285007,
                    "action": "add"},
                {
                    "value": "СРС",
                    "valueCode": "65",
                    "id": 16646095584,
                    "action": "add"},
                {
                    "value": "Сайт Ростелеком",
                    "valueCode": "62",
                    "id": 16645906161,
                    "action": "add"},
                {
                    "value": "ВТМ 2ЛТП",
                    "valueCode": "104",
                    "id": 414766570282,
                    "action": "add"},
                {
                    "value": "Дилеры лок.",
                    "valueCode": "67",
                    "id": 16646221866,
                    "action": "add"},
                {
                    "value": "ВТМ 1ЛТП",
                    "valueCode": "103",
                    "id": 414766570276,
                    "action": "add"},
                {
                    "value": "НПП ИТМ ЦК",
                    "valueCode": "142",
                    "id": 419771251224,
                    "action": "add"},
                {
                    "value": "НПП Интернет дилер",
                    "valueCode": "152",
                    "id": 419771251416,
                    "action": "add"},
                {
                    "value": "Входящий телемаркетинг",
                    "valueCode": "46",
                    "id": 3146686204,
                    "action": "add"},
                {
                    "value": "НПП Дилеры фед.",
                    "valueCode": "163",
                    "id": 419771264616,
                    "action": "add"},
                {
                    "value": "НПП Т2",
                    "valueCode": "160",
                    "id": 419771264480,
                    "action": "add"},
                {
                    "value": "НПП АП ФЛ",
                    "valueCode": "154",
                    "id": 419771251866,
                    "action": "add"},
                {
                    "value": "Интернет дилер",
                    "valueCode": "64",
                    "id": 16646032443,
                    "action": "add"},
                {
                    "value": "НПП ВТМ 1ЛТП",
                    "valueCode": "147",
                    "id": 419771251294,
                    "action": "add"},
                {
                    "value": "Исходящий телемаркетинг",
                    "valueCode": "47",
                    "id": 3146686205,
                    "action": "add"},
                {
                    "value": "НПП ВТМ 2ЛТП",
                    "valueCode": "148",
                    "id": 419771251336,
                    "action": "add"},
                {
                    "value": "АП ФЛ",
                    "valueCode": "51",
                    "id": 16548479598,
                    "action": "add"},
                {
                    "value": "ИТМ Ульяновск",
                    "valueCode": "101",
                    "id": 414766570252,
                    "action": "add"},
                {
                    "value": "Интернет партнер",
                    "valueCode": "63",
                    "id": 16645969302,
                    "action": "add"},
                {
                    "value": "ВТМ ЦК",
                    "valueCode": "102",
                    "id": 414766570262,
                    "action": "add"},
                {
                    "value": "ИТМ ЦК",
                    "valueCode": "58",
                    "id": 16620586620,
                    "action": "add"},
                {
                    "value": "ИТМ Партнер",
                    "valueCode": "59",
                    "id": 16620649761,
                    "action": "add"},
                {
                    "value": "АП ТБ Офис",
                    "valueCode": "99",
                    "id": 414766581428,
                    "action": "add"},
                {
                    "value": "Т2",
                    "valueCode": "105",
                    "id": 414766581418,
                    "action": "add"},
                {
                    "value": "НПП ИТМ Лидогенерация",
                    "valueCode": "143",
                    "id": 419771251236,
                    "action": "add"},
                {
                    "value": "НПП ВТМ НСК",
                    "valueCode": "149",
                    "id": 419771262072,
                    "action": "add"},
                {
                    "value": "НПП ИТМ Партнер",
                    "valueCode": "144",
                    "id": 419771251246,
                    "action": "add"},
                {
                    "value": "НПП Интернет партнер",
                    "valueCode": "153",
                    "id": 419771251836,
                    "action": "add"},
                {
                    "value": "ВТМ НСК",
                    "valueCode": "164",
                    "id": 419771264664,
                    "action": "add"},
                {
                    "value": "АП ТБ Выезд",
                    "valueCode": "53",
                    "id": 16595203938,
                    "action": "add"}]},
        {
            "propertyReference": {
                "codeName": "IS_PACKAGE",
                "valueType": "BOOLEAN",
                "id": 4068345243,
                "name": "Пакетное ПП",
                "isList": True,
                "propertyType": [
                    "COMM",
                    "CommercialOrder"]},
            "action": "add",
            "values": [
                {
                    "value": "False",
                    "action": "add"}]}],
     "marketSegments": [{"codeName": "2", "name": "Премиум-сегмент", "id": 369138186886},
                        {"codeName": "30", "name": "VIP ЛПР ФЛ", "id": 413442587890},
                        {"codeName": "3", "name": "Эконом-сегмент", "id": 369138189742},
                        {"codeName": "1", "name": "Физическое лицо", "id": 3134285105}],
     "productLines": [{"codeName": "INTERAKTIVNOE_TV", "name": "Интерактивное ТВ", "id": 2}],
     "products": [{"codeName": "IPTV", "name": "IPTV", "id": 3150187060, "parentId": 3150187055}],
     "productSpecification": [{"id": 3146686761, "instId": "-32874281136135794-0", "codeName": "IPTV", "version": "1.0",
                               "name": "Интерактивное ТВ B2C", "action": "add", "isComponent": False, "isMain": False,
                               "bundledProductSpecification": [
                                   {"id": 407150404590, "instId": "2081950167", "codeName": "ACCESS_IPTV",
                                    "version": "1.0", "name": "Доступ к услуге ИТВ", "action": "add",
                                    "isComponent": True, "isMain": False, "isMandatory": True, "cfs": [
                                       {"id": 419327576202, "outerSystem": "CDS", "outerId": "BASIC_SERVICE",
                                        "outerEntityType": "TYPE_SERVICE_CDS", "name": "Основная услуга",
                                        "action": "add"},
                                       {"id": 420976264334, "outerSystem": "VOLGA.START", "outerId": "22011599",
                                        "outerEntityType": "ONE-TIME_SERVICE",
                                        "name": "ЦНСИ_ФЛ_ТНГ Смена тарифного плана IPTV", "action": "add",
                                        "actionCommand": {"codeName": "CHANGE", "id": 3150202615, "name": "Изменить"}},
                                       {"id": 416440659426, "outerSystem": "UR.BIS", "outerId": "100021",
                                        "outerEntityType": "SRLS", "name": "Доступ к IPTV", "action": "add"}],
                                    "properties": [{"propertyReference": {"codeName": "CONNECTION_METHOD",
                                                                          "valueType": "STRING", "id": 410474424690,
                                                                          "name": "Способ подключения", "isList": True,
                                                                          "propertyType": ["TECH", "CFG_VAL_USE"],
                                                                          "reference": "CONNECTION_METHOD"},
                                                    "action": "add", "values": [
                                            {"value": "на сети РТК", "valueCode": "RTK_NETWORK", "id": 411015770690,
                                             "action": "add"}]}, {"propertyReference": {"codeName": "HIDE_PRICES",
                                                                                        "valueType": "BOOLEAN",
                                                                                        "id": 413705036790,
                                                                                        "name": "Скрывать цены",
                                                                                        "isList": True,
                                                                                        "propertyType": ["TECH",
                                                                                                         "COMM"]},
                                                                  "action": "add",
                                                                  "values": [{"value": "False", "action": "add"}]}],
                                    "productOffering": {"id": 416605264426, "instId": "-2003285682"}, "prices": [
                                       {"id": 420976261430, "globalId": 420976261430, "priceCategory": "COST",
                                        "parentId": 123456789, "name": "Разовая плата", "action": "add",
                                        "priceType": "ONE_TIME", "unitOfMeasure": "796", "lifecycleStatus": "ACTIVE",
                                        "price": {"currencyCode": "RUB", "dutyFreeAmount": 0, "taxIncludeAmount": 0,
                                                  "taxRate": 20},
                                        "validFor": {"startDateTime": "2017-12-01T00:00:00+03:00",
                                                     "endDateTime": "4000-12-31T23:59:59+03:00"}}], "totalPrices": [
                                       {"priceType": "ONE_TIME",
                                        "price": {"currencyCode": "RUB", "dutyFreeAmount": 0, "taxIncludeAmount": 0}}],
                                    "finalPrices": [{"id": 1, "priceType": "ONE_TIME",
                                                     "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                               "taxIncludeAmount": 0}, "priceCategory": "COST"}]},
                                   {"id": 3146687374, "instId": "-1602141365", "codeName": "base_iptv",
                                    "version": "1.0", "name": "Основная услуга ИТВ", "action": "add",
                                    "isComponent": True, "isMain": True, "isMandatory": True, "cfs": [
                                       {"id": 419327608932, "outerSystem": "CDS", "outerId": "BASIC_SERVICE",
                                        "outerEntityType": "TYPE_SERVICE_CDS", "name": "Основная услуга",
                                        "action": "add"}],
                                    "productOffering": {"id": 416605264426, "instId": "-2003285682"}},
                                   {"id": 3146701140, "instId": "-617870493", "codeName": "Additional services IPTV",
                                    "version": "1.0", "name": "Дополнительные услуги ИТВ", "action": "add",
                                    "isComponent": True, "isGrouping": True, "isMain": False,
                                    "bundledProductSpecification": [
                                        {"id": 415331357514, "instId": "-1699042724", "codeName": "LOOK_TOGETHER",
                                         "version": "1.0", "name": "Смотрим вместе", "action": "add",
                                         "isComponent": True, "isMain": False, "isMandatory": True, "prices": [
                                            {"id": 416627113490, "globalId": 416627113490, "priceCategory": "COST",
                                             "parentId": 123456789, "name": "Периодическая плата", "action": "add",
                                             "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "unitOfMeasure": "796", "lifecycleStatus": "ACTIVE",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                       "taxIncludeAmount": 0, "taxRate": 20},
                                             "validFor": {"startDateTime": "2020-09-20T00:00:00+03:00",
                                                          "endDateTime": "4000-12-31T23:59:59+03:00"}}],
                                         "totalPrices": [{"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                                          "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                                    "taxIncludeAmount": 0}}], "finalPrices": [
                                            {"id": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                       "taxIncludeAmount": 0},
                                             "intervals": [{"from": 1, "unitOfMeasure": "0"}],
                                             "priceCategory": "COST"}]},
                                        {"id": 3146701150, "instId": "1767419549", "codeName": "Multiscreen",
                                         "version": "1.0", "name": "Мультискрин", "action": "add", "isComponent": True,
                                         "isMain": False, "isMandatory": True, "cfs": [
                                            {"id": 387917062690, "outerSystem": "MPZ_TEST", "outerId": "multiscreen",
                                             "outerEntityType": "OPTION", "name": "multiscreen", "action": "add"},
                                            {"id": 423261985502, "outerSystem": "MPZ", "outerId": "multiscreen",
                                             "outerEntityType": "OPTION", "name": "multiscreen", "action": "add"},
                                            {"id": 394379132790, "outerSystem": "MPZ_STAGE", "outerId": "multiscreen",
                                             "outerEntityType": "OPTION", "name": "multiscreen", "action": "add"}],
                                         "properties": [{"propertyReference": {"codeName": "Description_long",
                                                                               "valueType": "STRING", "id": 5079485217,
                                                                               "name": "Полное коммерческое описание",
                                                                               "isList": True,
                                                                               "propertyType": ["TECH", "COMM",
                                                                                                "PRICE"]},
                                                         "action": "add", "values": [{
                                                 "value": "Услуга, которая позволяет объединить до 5 устройств под одной учетной записью без дополнительной платы. Смотрите там, где удобно именно вам: на экране телевизора дома, на компьютере, планшете или смартфоне. Можно ставить на паузу на одном устройстве и начать просмотр с того же места на другом.",
                                                 "action": "add"}]}, {
                                                            "propertyReference": {"codeName": "SHORT_BUSINESS_NAME",
                                                                                  "valueType": "STRING",
                                                                                  "id": 5078853807,
                                                                                  "name": "Краткое коммерческое наименование",
                                                                                  "isList": True,
                                                                                  "propertyType": ["TECH", "CFS",
                                                                                                   "COMM", "PRICE",
                                                                                                   "CommercialOrder"]},
                                                            "action": "add",
                                                            "values": [{"value": "Мультискрин", "action": "add"}]}, {
                                                            "propertyReference": {"codeName": "Description_short",
                                                                                  "valueType": "STRING",
                                                                                  "id": 5080116627,
                                                                                  "name": "Краткое коммерческое описание",
                                                                                  "isList": True,
                                                                                  "propertyType": ["TECH", "COMM",
                                                                                                   "PRICE"]},
                                                            "action": "add", "values": [
                                                 {"value": "ТВ на смартфоне, планшете и ноутбуке - до 5 устройств",
                                                  "action": "add"}]}], "prices": [
                                            {"id": 416627113348, "globalId": 416627113348, "priceCategory": "COST",
                                             "parentId": 123456789, "name": "Периодическая плата", "action": "add",
                                             "quantity": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "unitOfMeasure": "796", "lifecycleStatus": "ACTIVE",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                       "taxIncludeAmount": 0, "taxRate": 20},
                                             "validFor": {"startDateTime": "2017-10-01T00:00:00+03:00",
                                                          "endDateTime": "4000-12-31T23:59:59+03:00"}}],
                                         "totalPrices": [{"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                                          "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                                    "taxIncludeAmount": 0}}], "finalPrices": [
                                            {"id": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0,
                                                       "taxIncludeAmount": 0},
                                             "intervals": [{"from": 1, "unitOfMeasure": "0"}],
                                             "priceCategory": "COST"}]},
                                        {"id": 3146701142, "instId": "-1989337163", "codeName": "Multiroom",
                                         "version": "1.0", "name": "Мультирум", "action": "add", "isComponent": True,
                                         "isMain": False, "cfs": [
                                            {"id": 374739424290, "outerSystem": "MPZ_TEST", "outerId": "multiroom_new",
                                             "outerEntityType": "OPTION", "name": "Мультирум (новый)", "action": "add"},
                                            {"id": 394379132490, "outerSystem": "MPZ_STAGE", "outerId": "multiroom_new",
                                             "outerEntityType": "OPTION", "name": "Мультирум (новый)", "action": "add"},
                                            {"id": 101933990757, "outerSystem": "MPZ", "outerId": "multiroom_new",
                                             "outerEntityType": "OPTION", "name": "Мультирум (новый)",
                                             "action": "add"}], "properties": [{"propertyReference": {
                                            "codeName": "NUMBER_STB_MULTIROOM", "valueType": "NUMBER",
                                            "id": 77402133732,
                                            "name": "Количество дополнительных ТВ-приставок Мультирум", "isList": True,
                                            "propertyType": ["TECH", "CFG_VAL_USE"],
                                            "reference": "NUMBER_STB_MULTIROOM"}, "action": "add", "values": [
                                            {"value": "1 доп. приставка", "valueCode": "1", "addFields": [
                                                {"codeName": "PRIORITY_OUTPUT_VK", "name": "Приоритет вывода ВК",
                                                 "value": 1}], "id": 77401628604, "action": "add"}]}, {
                                            "propertyReference": {
                                                "codeName": "Description_short",
                                                "valueType": "STRING",
                                                "id": 5080116627,
                                                "name": "Краткое коммерческое описание",
                                                "isList": True,
                                                "propertyType": ["TECH", "COMM",
                                                                 "PRICE"]},
                                            "action": "add", "values": [
                                                {"value": "Интерактивное ТВ в любой точке дома", "action": "add"}]}, {
                                            "propertyReference": {
                                                "codeName": "Description_long",
                                                "valueType": "STRING",
                                                "id": 5079485217,
                                                "name": "Полное коммерческое описание",
                                                "isList": True,
                                                "propertyType": ["TECH", "COMM",
                                                                 "PRICE"]},
                                            "action": "add", "values": [{
                                                "value": "Возможность смотреть фильмы, сериалы и передачи на нескольких телевизорах, в том числе одновременно",
                                                "action": "add"}]},
                                            {"propertyReference": {
                                                "codeName": "SHORT_BUSINESS_NAME",
                                                "valueType": "STRING",
                                                "id": 5078853807,
                                                "name": "Краткое коммерческое наименование",
                                                "isList": True,
                                                "propertyType": ["TECH", "CFS",
                                                                 "COMM", "PRICE",
                                                                 "CommercialOrder"]},
                                                "action": "add", "values": [
                                                {"value": "Мультирум",
                                                 "action": "add"}]}], "prices": [
                                            {"id": 423405010638, "globalId": 416627155648, "priceCategory": "COST",
                                             "parentId": 123456789, "name": "Периодическая плата", "action": "add",
                                             "quantity": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "unitOfMeasure": "796", "isPromo": True, "lifecycleStatus": "ACTIVE",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0.83,
                                                       "taxIncludeAmount": 1, "taxRate": 20},
                                             "validFor": {"startDateTime": "2025-04-03T00:00:00+03:00",
                                                          "endDateTime": "4001-01-01T02:59:59+03:00"}, "cfs": [
                                                {"id": 423405010646, "outerSystem": "VOLGA.START",
                                                 "outerId": "34022308", "outerEntityType": "SERVICE",
                                                 "name": "ТНГ_ИТВ_АКЦ._Мультирум за 1 руб.", "action": "add"},
                                                {"id": 423405010648, "outerSystem": "VOLGA.START",
                                                 "outerId": "22011601", "outerEntityType": "ONE-TIME_SERVICE",
                                                 "name": "ЦНСИ_ФЛ_ТНГ Подключение по Акции IPTV", "action": "add",
                                                 "actionCommand": {"codeName": "TURN_ON", "id": 3150202616,
                                                                   "name": "Подключить"}}]}], "totalPrices": [
                                            {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0.83,
                                                       "taxIncludeAmount": 1}}], "finalPrices": [
                                            {"id": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 0.83,
                                                       "taxIncludeAmount": 1},
                                             "intervals": [{"from": 1, "unitOfMeasure": "0"}],
                                             "priceCategory": "COST"}]}],
                                    "productOffering": {"id": 416627107864, "instId": "-2011004999"}, "totalPrices": [
                                       {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                        "price": {"currencyCode": "RUB", "dutyFreeAmount": 0.83,
                                                  "taxIncludeAmount": 1}}]},
                                   {"id": 3146687379, "instId": "-100196451", "codeName": "Basic_channel_packages",
                                    "version": "1.0", "name": "Основные пакеты каналов", "action": "add",
                                    "isComponent": True, "isGrouping": True, "isMain": False, "isMandatory": True,
                                    "bundledProductSpecification": [
                                        {"id": 416058165092, "instId": "-1902689887", "codeName": "TRANSFORMER_LIGHT",
                                         "version": "1.0", "name": "Стартовый", "action": "add", "isComponent": True,
                                         "isMain": False, "isMandatory": True, "cfs": [
                                            {"id": 416090356236, "outerSystem": "MDS", "outerId": "98776085",
                                             "outerEntityType": "TV_SERVICE_BUNDLE", "name": "Стартовый",
                                             "action": "add"},
                                            {"id": 419327575826, "outerSystem": "CDS", "outerId": "BASIC_SERVICE",
                                             "outerEntityType": "TYPE_SERVICE_CDS", "name": "Основная услуга",
                                             "action": "add"},
                                            {"id": 423261985522, "outerSystem": "MPZ", "outerId": "iptv_alacarte_light",
                                             "outerEntityType": "OPTION", "action": "add"},
                                            {"id": 416440659672, "outerSystem": "UR.BIS", "outerId": "100015",
                                             "outerEntityType": "SRLS", "name": "Предоставление услуг IP - телевидения",
                                             "action": "add", "properties": [{"propertyReference": {
                                                "codeName": "SFC_TYPE_URAL", "valueType": "STRING", "id": 411161235890,
                                                "name": " Тип CFS МРФ Урал", "isList": True, "propertyType": ["CFS"],
                                                "reference": "SFC_TYPE_URAL"}, "action": "add", "values": [
                                                {"value": "Технологический CFS (Автосоздание)",
                                                 "valueCode": "TECH_CFS_AUTOCREATION", "id": 415396174602,
                                                 "action": "add"},
                                                {"value": "Основная услуга", "valueCode": "MAIN_SERVICE",
                                                 "id": 411160283190, "action": "add"}]}]},
                                            {"id": 416124549992, "outerSystem": "ONLIME_SITE",
                                             "outerId": "RTK_IPTV_PACK_41", "outerEntityType": "RATE_PLAN_IPTV",
                                             "name": "Стартовый", "action": "add"},
                                            {"id": 416467756212, "outerSystem": "MDS", "outerId": "318",
                                             "outerEntityType": "MAIN_PACKAGE", "name": "Стартовый", "action": "add"}],
                                         "properties": [{"propertyReference": {"codeName": "HIDE_PRICES",
                                                                               "valueType": "BOOLEAN",
                                                                               "id": 413705036790,
                                                                               "name": "Скрывать цены", "isList": True,
                                                                               "propertyType": ["TECH", "COMM"]},
                                                         "action": "add",
                                                         "values": [{"value": "False", "action": "add"}]}, {
                                                            "propertyReference": {"codeName": "RT.RU_priority",
                                                                                  "valueType": "NUMBER",
                                                                                  "id": 3150200311,
                                                                                  "name": "Приоритет вывода информации_RT.RU",
                                                                                  "isList": True,
                                                                                  "propertyType": ["TECH", "COMM",
                                                                                                   "PRICE"]},
                                                            "action": "add",
                                                            "values": [{"value": "130", "action": "add"}]}], "prices": [
                                            {"id": 416954957332, "globalId": 416099618932, "priceCategory": "COST",
                                             "parentId": 123456789, "name": "Периодическая плата", "action": "add",
                                             "quantity": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "unitOfMeasure": "796", "lifecycleStatus": "ACTIVE",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 233.33,
                                                       "taxIncludeAmount": 280, "taxRate": 20},
                                             "validFor": {"startDateTime": "2021-01-25T00:00:00+03:00",
                                                          "endDateTime": "4000-12-31T23:59:59+03:00"}, "cfs": [
                                                {"id": 416954957266, "outerSystem": "VOLGA.START",
                                                 "outerId": "22011592", "outerEntityType": "ONE-TIME_SERVICE",
                                                 "name": "ЦНСИ_ФЛ_ТНГ Основные пакеты каналов IPTV", "action": "add",
                                                 "actionCommand": {"codeName": "TURN_ON", "id": 3150202616,
                                                                   "name": "Подключить"}},
                                                {"id": 416954957330, "outerSystem": "VOLGA.START",
                                                 "outerId": "31122364", "outerEntityType": "SERVICE",
                                                 "name": "ТНГ_ИТВ_Стартовый 2021", "action": "add"},
                                                {"id": 423323569214, "outerSystem": "VOLGA.START",
                                                 "outerId": "22011577", "outerEntityType": "ONE-TIME_SERVICE",
                                                 "name": "ЦНСИ_ТНГ Съемка Основных  пакетов каналов IPTV",
                                                 "action": "add",
                                                 "actionCommand": {"codeName": "TURN_OFF", "id": 3150202618,
                                                                   "name": "Отключить"}}]}], "totalPrices": [
                                            {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 233.33,
                                                       "taxIncludeAmount": 280}}], "finalPrices": [
                                            {"id": 1, "priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                             "price": {"currencyCode": "RUB", "dutyFreeAmount": 233.33,
                                                       "taxIncludeAmount": 280},
                                             "intervals": [{"from": 1, "unitOfMeasure": "0"}],
                                             "priceCategory": "COST"}]}], "properties": [{"propertyReference": {
                                       "codeName": "SHORT_BUSINESS_NAME", "valueType": "STRING", "id": 5078853807,
                                       "name": "Краткое коммерческое наименование", "isList": True,
                                       "propertyType": ["TECH", "CFS", "COMM", "PRICE", "CommercialOrder"]},
                                       "action": "add", "values": [
                                           {"value": "Пакет каналов", "action": "add"}]}], "totalPrices": [
                                       {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
                                        "price": {"currencyCode": "RUB", "dutyFreeAmount": 233.33,
                                                  "taxIncludeAmount": 280}}]}], "products": [
             {"codeName": "IPTV", "name": "IPTV", "id": 3150187060, "parentId": 3150187055}],
                               "productOffering": {"id": 416099602586, "instId": "-1875946579"}, "totalPrices": [
             {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
              "price": {"currencyCode": "RUB", "dutyFreeAmount": 234.16000000000003, "taxIncludeAmount": 281}},
             {"priceType": "ONE_TIME", "price": {"currencyCode": "RUB", "dutyFreeAmount": 0, "taxIncludeAmount": 0}}]}],
     "totalPrices": [
         {"priceType": "ONE_TIME", "price": {"currencyCode": "RUB", "dutyFreeAmount": 0, "taxIncludeAmount": 0}},
         {"priceType": "RECURRING", "recurringChargePeriod": "MONTH",
          "price": {"currencyCode": "RUB", "dutyFreeAmount": 234.16, "taxIncludeAmount": 281}}],
     "offerProducts": [{"action": "add", "codeName": "IPTV"}]}],
    "outputSets": [{"outputSetId": "priceList", "items": [{"id": "generate", "value": True}]}], "version": "2.0"}
}
