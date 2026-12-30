from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.certificate_summary_dto_paged_result import CertificateSummaryDtoPagedResult
from ...models.quality_certificates_list_status import check_quality_certificates_list_status
from ...models.quality_certificates_list_status import QualityCertificatesListStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    status: QualityCertificatesListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    sales_order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    json_customer_id: str | Unset = UNSET
    if not isinstance(customer_id, Unset):
        json_customer_id = str(customer_id)
    params["customerId"] = json_customer_id

    json_sales_order_id: str | Unset = UNSET
    if not isinstance(sales_order_id, Unset):
        json_sales_order_id = str(sales_order_id)
    params["salesOrderId"] = json_sales_order_id

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["search"] = search

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/quality/certificates",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CertificateSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = CertificateSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CertificateSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: QualityCertificatesListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    sales_order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[CertificateSummaryDtoPagedResult]:
    """ Danh sách chứng nhận chất lượng đã cấp theo lô.

    Args:
        status (QualityCertificatesListStatus | Unset):
        product_id (UUID | Unset):
        customer_id (UUID | Unset):
        sales_order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificateSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
product_id=product_id,
customer_id=customer_id,
sales_order_id=sales_order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    status: QualityCertificatesListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    sales_order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> CertificateSummaryDtoPagedResult | None:
    """ Danh sách chứng nhận chất lượng đã cấp theo lô.

    Args:
        status (QualityCertificatesListStatus | Unset):
        product_id (UUID | Unset):
        customer_id (UUID | Unset):
        sales_order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificateSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
status=status,
product_id=product_id,
customer_id=customer_id,
sales_order_id=sales_order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: QualityCertificatesListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    sales_order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[CertificateSummaryDtoPagedResult]:
    """ Danh sách chứng nhận chất lượng đã cấp theo lô.

    Args:
        status (QualityCertificatesListStatus | Unset):
        product_id (UUID | Unset):
        customer_id (UUID | Unset):
        sales_order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificateSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        status=status,
product_id=product_id,
customer_id=customer_id,
sales_order_id=sales_order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: QualityCertificatesListStatus | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    sales_order_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    to: datetime.date | Unset = UNSET,
    search: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> CertificateSummaryDtoPagedResult | None:
    """ Danh sách chứng nhận chất lượng đã cấp theo lô.

    Args:
        status (QualityCertificatesListStatus | Unset):
        product_id (UUID | Unset):
        customer_id (UUID | Unset):
        sales_order_id (UUID | Unset):
        from_ (datetime.date | Unset):
        to (datetime.date | Unset):
        search (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificateSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
status=status,
product_id=product_id,
customer_id=customer_id,
sales_order_id=sales_order_id,
from_=from_,
to=to,
search=search,
page=page,
page_size=page_size,

    )).parsed
