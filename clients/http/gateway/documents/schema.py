from pydantic import BaseModel


class DocumentSchema(BaseModel):
    """
    Структура документа
    """
    url: str
    document: str

class ContractSchema(BaseModel):
    """
    Структура контракта
    """
    url: str
    document: str

class GetTariffDocumentResponseSchema(BaseModel):
    """
    Структура ответа на получение тарифного документа
    """
    tariff: DocumentSchema

class GetContractDocumentResponseSchema(BaseModel):
    """
    Структура получения ответа на получение контрактного документа
    """
    contract: ContractSchema