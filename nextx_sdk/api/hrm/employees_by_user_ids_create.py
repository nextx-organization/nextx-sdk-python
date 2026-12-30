from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.employee_by_user_dto import EmployeeByUserDto
from ...models.get_employees_by_user_ids_request import GetEmployeesByUserIdsRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: GetEmployeesByUserIdsRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/hrm/employees/by-user-ids",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[EmployeeByUserDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = EmployeeByUserDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[EmployeeByUserDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GetEmployeesByUserIdsRequest | Unset = UNSET,

) -> Response[list[EmployeeByUserDto]]:
    """ Tìm hồ sơ nhân sự theo tài khoản đăng nhập. Tài khoản chưa nối hồ sơ thì không có trong kết quả.

    Args:
        body (GetEmployeesByUserIdsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[EmployeeByUserDto]]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: GetEmployeesByUserIdsRequest | Unset = UNSET,

) -> list[EmployeeByUserDto] | None:
    """ Tìm hồ sơ nhân sự theo tài khoản đăng nhập. Tài khoản chưa nối hồ sơ thì không có trong kết quả.

    Args:
        body (GetEmployeesByUserIdsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[EmployeeByUserDto]
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: GetEmployeesByUserIdsRequest | Unset = UNSET,

) -> Response[list[EmployeeByUserDto]]:
    """ Tìm hồ sơ nhân sự theo tài khoản đăng nhập. Tài khoản chưa nối hồ sơ thì không có trong kết quả.

    Args:
        body (GetEmployeesByUserIdsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[EmployeeByUserDto]]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: GetEmployeesByUserIdsRequest | Unset = UNSET,

) -> list[EmployeeByUserDto] | None:
    """ Tìm hồ sơ nhân sự theo tài khoản đăng nhập. Tài khoản chưa nối hồ sơ thì không có trong kết quả.

    Args:
        body (GetEmployeesByUserIdsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[EmployeeByUserDto]
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
