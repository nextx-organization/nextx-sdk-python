from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.pt_eligible_member_dto import PtEligibleMemberDto
from typing import cast



def _get_kwargs(
    *,
    query: str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["query"] = query


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gym/members/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[PtEligibleMemberDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = PtEligibleMemberDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[PtEligibleMemberDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,

) -> Response[ProblemDetails | list[PtEligibleMemberDto]]:
    """ Tìm hội viên còn gói tập với huấn luyện viên theo tên hoặc số điện thoại, để đặt buổi. Tối đa 20 kết
    quả. Muốn tìm mọi hội viên thì dùng lệnh lấy danh sách hội viên.

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[PtEligibleMemberDto]]
     """


    kwargs = _get_kwargs(
        query=query,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    query: str,

) -> ProblemDetails | list[PtEligibleMemberDto] | None:
    """ Tìm hội viên còn gói tập với huấn luyện viên theo tên hoặc số điện thoại, để đặt buổi. Tối đa 20 kết
    quả. Muốn tìm mọi hội viên thì dùng lệnh lấy danh sách hội viên.

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[PtEligibleMemberDto]
     """


    return sync_detailed(
        client=client,
query=query,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str,

) -> Response[ProblemDetails | list[PtEligibleMemberDto]]:
    """ Tìm hội viên còn gói tập với huấn luyện viên theo tên hoặc số điện thoại, để đặt buổi. Tối đa 20 kết
    quả. Muốn tìm mọi hội viên thì dùng lệnh lấy danh sách hội viên.

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[PtEligibleMemberDto]]
     """


    kwargs = _get_kwargs(
        query=query,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str,

) -> ProblemDetails | list[PtEligibleMemberDto] | None:
    """ Tìm hội viên còn gói tập với huấn luyện viên theo tên hoặc số điện thoại, để đặt buổi. Tối đa 20 kết
    quả. Muốn tìm mọi hội viên thì dùng lệnh lấy danh sách hội viên.

    Args:
        query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[PtEligibleMemberDto]
     """


    return (await asyncio_detailed(
        client=client,
query=query,

    )).parsed
