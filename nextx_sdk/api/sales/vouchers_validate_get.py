from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.voucher_validation_dto import VoucherValidationDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    code: str,
    order_subtotal: float | Unset = UNSET,
    shipping_fee: float | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["code"] = code

    params["orderSubtotal"] = order_subtotal

    params["shippingFee"] = shipping_fee

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_customer_id: str | Unset = UNSET
    if not isinstance(customer_id, Unset):
        json_customer_id = str(customer_id)
    params["customerId"] = json_customer_id

    json_customer_group_id: str | Unset = UNSET
    if not isinstance(customer_group_id, Unset):
        json_customer_group_id = str(customer_group_id)
    params["customerGroupId"] = json_customer_group_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/vouchers/validate",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | VoucherValidationDto | None:
    if response.status_code == 200:
        response_200 = VoucherValidationDto.from_dict(response.json())



        return response_200

    if response.status_code == 422:
        response_422 = ProblemDetails.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | VoucherValidationDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    order_subtotal: float | Unset = UNSET,
    shipping_fee: float | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | VoucherValidationDto]:
    """ Kiểm tra mã giảm giá có dùng được cho đơn hàng không. Không trừ lượt dùng.

    Args:
        code (str):
        order_subtotal (float | Unset):
        shipping_fee (float | Unset):
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        customer_group_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | VoucherValidationDto]
     """


    kwargs = _get_kwargs(
        code=code,
order_subtotal=order_subtotal,
shipping_fee=shipping_fee,
branch_id=branch_id,
customer_id=customer_id,
customer_group_id=customer_group_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    order_subtotal: float | Unset = UNSET,
    shipping_fee: float | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,

) -> ProblemDetails | VoucherValidationDto | None:
    """ Kiểm tra mã giảm giá có dùng được cho đơn hàng không. Không trừ lượt dùng.

    Args:
        code (str):
        order_subtotal (float | Unset):
        shipping_fee (float | Unset):
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        customer_group_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | VoucherValidationDto
     """


    return sync_detailed(
        client=client,
code=code,
order_subtotal=order_subtotal,
shipping_fee=shipping_fee,
branch_id=branch_id,
customer_id=customer_id,
customer_group_id=customer_group_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    order_subtotal: float | Unset = UNSET,
    shipping_fee: float | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | VoucherValidationDto]:
    """ Kiểm tra mã giảm giá có dùng được cho đơn hàng không. Không trừ lượt dùng.

    Args:
        code (str):
        order_subtotal (float | Unset):
        shipping_fee (float | Unset):
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        customer_group_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | VoucherValidationDto]
     """


    kwargs = _get_kwargs(
        code=code,
order_subtotal=order_subtotal,
shipping_fee=shipping_fee,
branch_id=branch_id,
customer_id=customer_id,
customer_group_id=customer_group_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    code: str,
    order_subtotal: float | Unset = UNSET,
    shipping_fee: float | Unset = UNSET,
    branch_id: UUID | Unset = UNSET,
    customer_id: UUID | Unset = UNSET,
    customer_group_id: UUID | Unset = UNSET,

) -> ProblemDetails | VoucherValidationDto | None:
    """ Kiểm tra mã giảm giá có dùng được cho đơn hàng không. Không trừ lượt dùng.

    Args:
        code (str):
        order_subtotal (float | Unset):
        shipping_fee (float | Unset):
        branch_id (UUID | Unset):
        customer_id (UUID | Unset):
        customer_group_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | VoucherValidationDto
     """


    return (await asyncio_detailed(
        client=client,
code=code,
order_subtotal=order_subtotal,
shipping_fee=shipping_fee,
branch_id=branch_id,
customer_id=customer_id,
customer_group_id=customer_group_id,

    )).parsed
