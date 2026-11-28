from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.district_dto import DistrictDto
from ...models.problem_details import ProblemDetails
from typing import cast



def _get_kwargs(
    province_code: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/sales/open/address-codes/provinces/{province_code}/districts".format(province_code=quote(str(province_code), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | list[DistrictDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = DistrictDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | list[DistrictDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    province_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | list[DistrictDto]]:
    """ (Ngừng dùng) Mã quận/huyện theo tỉnh

     Giữ tương thích: cấp quận/huyện đã bỏ từ 01/07/2025 nên luôn trả danh sách rỗng với tỉnh hợp lệ.
    Dùng /wards. Mã tỉnh không có ⇒ 404 OPEN_API_PROVINCE_NOT_FOUND.

    Args:
        province_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[DistrictDto]]
     """


    kwargs = _get_kwargs(
        province_code=province_code,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    province_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[DistrictDto] | None:
    """ (Ngừng dùng) Mã quận/huyện theo tỉnh

     Giữ tương thích: cấp quận/huyện đã bỏ từ 01/07/2025 nên luôn trả danh sách rỗng với tỉnh hợp lệ.
    Dùng /wards. Mã tỉnh không có ⇒ 404 OPEN_API_PROVINCE_NOT_FOUND.

    Args:
        province_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[DistrictDto]
     """


    return sync_detailed(
        province_code=province_code,
client=client,

    ).parsed

async def asyncio_detailed(
    province_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ProblemDetails | list[DistrictDto]]:
    """ (Ngừng dùng) Mã quận/huyện theo tỉnh

     Giữ tương thích: cấp quận/huyện đã bỏ từ 01/07/2025 nên luôn trả danh sách rỗng với tỉnh hợp lệ.
    Dùng /wards. Mã tỉnh không có ⇒ 404 OPEN_API_PROVINCE_NOT_FOUND.

    Args:
        province_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[DistrictDto]]
     """


    kwargs = _get_kwargs(
        province_code=province_code,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    province_code: str,
    *,
    client: AuthenticatedClient | Client,

) -> ProblemDetails | list[DistrictDto] | None:
    """ (Ngừng dùng) Mã quận/huyện theo tỉnh

     Giữ tương thích: cấp quận/huyện đã bỏ từ 01/07/2025 nên luôn trả danh sách rỗng với tỉnh hợp lệ.
    Dùng /wards. Mã tỉnh không có ⇒ 404 OPEN_API_PROVINCE_NOT_FOUND.

    Args:
        province_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[DistrictDto]
     """


    return (await asyncio_detailed(
        province_code=province_code,
client=client,

    )).parsed
