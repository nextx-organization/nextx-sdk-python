from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.leave_adjustment_dto import LeaveAdjustmentDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    employee_id: UUID,
    *,
    year: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["year"] = year


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/employees/{employee_id}/leave-adjustments".format(employee_id=quote(str(employee_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[LeaveAdjustmentDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = LeaveAdjustmentDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[LeaveAdjustmentDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,

) -> Response[list[LeaveAdjustmentDto]]:
    """ Các lần cộng, trừ phép bằng tay của một nhân viên.

    Args:
        employee_id (UUID):
        year (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LeaveAdjustmentDto]]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
year=year,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,

) -> list[LeaveAdjustmentDto] | None:
    """ Các lần cộng, trừ phép bằng tay của một nhân viên.

    Args:
        employee_id (UUID):
        year (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LeaveAdjustmentDto]
     """


    return sync_detailed(
        employee_id=employee_id,
client=client,
year=year,

    ).parsed

async def asyncio_detailed(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,

) -> Response[list[LeaveAdjustmentDto]]:
    """ Các lần cộng, trừ phép bằng tay của một nhân viên.

    Args:
        employee_id (UUID):
        year (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LeaveAdjustmentDto]]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
year=year,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,

) -> list[LeaveAdjustmentDto] | None:
    """ Các lần cộng, trừ phép bằng tay của một nhân viên.

    Args:
        employee_id (UUID):
        year (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LeaveAdjustmentDto]
     """


    return (await asyncio_detailed(
        employee_id=employee_id,
client=client,
year=year,

    )).parsed
