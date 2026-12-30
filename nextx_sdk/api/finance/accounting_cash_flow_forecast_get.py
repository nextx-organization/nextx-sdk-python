from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cash_flow_forecast_dto import CashFlowForecastDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    months: int | Unset = 12,
    plan_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_version, Unset):
        headers["X-Api-Version"] = x_api_version



    

    params: dict[str, Any] = {}

    json_legal_entity_id: str | Unset = UNSET
    if not isinstance(legal_entity_id, Unset):
        json_legal_entity_id = str(legal_entity_id)
    params["legalEntityId"] = json_legal_entity_id

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    params["months"] = months

    json_plan_id: str | Unset = UNSET
    if not isinstance(plan_id, Unset):
        json_plan_id = str(plan_id)
    params["planId"] = json_plan_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/cash-flow-forecast",
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CashFlowForecastDto | None:
    if response.status_code == 200:
        response_200 = CashFlowForecastDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CashFlowForecastDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    months: int | Unset = 12,
    plan_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[CashFlowForecastDto]:
    """ Dự báo tiền vào và tiền ra theo tháng, từ hoá đơn còn phải thu, phải trả và các khoản đến hạn.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        months (int | Unset):  Default: 12.
        plan_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CashFlowForecastDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
from_=from_,
months=months,
plan_id=plan_id,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    months: int | Unset = 12,
    plan_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> CashFlowForecastDto | None:
    """ Dự báo tiền vào và tiền ra theo tháng, từ hoá đơn còn phải thu, phải trả và các khoản đến hạn.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        months (int | Unset):  Default: 12.
        plan_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CashFlowForecastDto
     """


    return sync_detailed(
        client=client,
legal_entity_id=legal_entity_id,
from_=from_,
months=months,
plan_id=plan_id,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    months: int | Unset = 12,
    plan_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[CashFlowForecastDto]:
    """ Dự báo tiền vào và tiền ra theo tháng, từ hoá đơn còn phải thu, phải trả và các khoản đến hạn.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        months (int | Unset):  Default: 12.
        plan_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CashFlowForecastDto]
     """


    kwargs = _get_kwargs(
        legal_entity_id=legal_entity_id,
from_=from_,
months=months,
plan_id=plan_id,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    legal_entity_id: UUID | Unset = UNSET,
    from_: datetime.date | Unset = UNSET,
    months: int | Unset = 12,
    plan_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> CashFlowForecastDto | None:
    """ Dự báo tiền vào và tiền ra theo tháng, từ hoá đơn còn phải thu, phải trả và các khoản đến hạn.

    Args:
        legal_entity_id (UUID | Unset):
        from_ (datetime.date | Unset):
        months (int | Unset):  Default: 12.
        plan_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CashFlowForecastDto
     """


    return (await asyncio_detailed(
        client=client,
legal_entity_id=legal_entity_id,
from_=from_,
months=months,
plan_id=plan_id,
x_api_version=x_api_version,

    )).parsed
