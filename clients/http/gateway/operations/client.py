from typing import TypedDict

from httpx import Response, QueryParams

from clients.http.client import HTTPClient


class GetOperationsSummaryQueryDict(TypedDict):
    accountId: str

class GetOperationsQueryDict(TypedDict):
    accountId: str


class MakeOperationRequestDict(TypedDict):
    status: str
    amount: float
    cardId: str
    accountId: str

class MakePurchaseOperationRequestDict(MakeOperationRequestDict):
    category: str



class OperationsGatewayHTTPClient(HTTPClient):

    def get_operation_api(self, operation_id: str) -> Response:
        """
        Получение информации об операции по operation_id.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """

        return self.client.get(f"/api/v1/operations/{operation_id}")

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Получение чека по операции по operation_id.

        :param operation_id: Идентификатор операции.
        :return: Ответ от сервера (объект httpx.Response).
        """

        return self.client.get(f"/api/v1/operations/operation-receipt/{operation_id}")

    def get_operations_api(self, query: GetOperationsQueryDict) -> Response:
        """
        Получение списка операций для определенного счета.

        :param query: Словарь с параметрами запроса, содержащий accountId.
        :return: Ответ от сервера (объект httpx.Response).
        """

        return self.client.get(f"/api/v1/operations", params=QueryParams(**query))

    def get_operations_summary_api(self, query: GetOperationsSummaryQueryDict) -> Response:
        """
        Получение статистики по операциям для определенного счета.

        :param query: Словарь с параметрами запроса, содержащий accountId.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.get(f"/api/v1/operations/operations-summary", params=QueryParams(**query))

    def make_fee_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции комиссии.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-fee-operation", json=request)

    def make_top_up_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции пополнения.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-top-up-operation", json=request)

    def make_cashback_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции кэшбэка.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-cashback-operation", json=request)

    def make_transfer_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции перевода.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-transfer-operation", json=request)

    def make_purchase_operation_api(self, request: MakePurchaseOperationRequestDict) -> Response:
        """
        Создание операции покупки.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-purchase-operation", json=request)

    def make_bill_payment_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции оплаты по счету.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-bill-payment-operation", json=request)

    def make_cash_withdrawal_operation_api(self, request: MakeOperationRequestDict) -> Response:
        """
        Создание операции снятия наличных денег.

        :param request: Словарь с данными создаваемой операции.
        :return:Ответ от сервера (объект httpx.Response).
        """

        return self.client.post("/api/v1/operations/make-cash-withdrawal-operation", json=request)
