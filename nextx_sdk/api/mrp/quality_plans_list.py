from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.inspection_plan_dto import InspectionPlanDto
from ...models.quality_plans_list_point import check_quality_plans_list_point
from ...models.quality_plans_list_point import QualityPlansListPoint
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    point: QualityPlansListPoint | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    include_inactive: bool | Unset = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_point: str | Unset = UNSET
    if not isinstance(point, Unset):
        json_point = point

    params["point"] = json_point

    json_product_id: str | Unset = UNSET
    if not isinstance(product_id, Unset):
        json_product_id = str(product_id)
    params["productId"] = json_product_id

    params["includeInactive"] = include_inactive


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/mrp/quality/plans",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[InspectionPlanDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = InspectionPlanDto.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[InspectionPlanDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    point: QualityPlansListPoint | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    include_inactive: bool | Unset = False,

) -> Response[list[InspectionPlanDto]]:
    """ Danh sách kế hoạch kiểm tra chất lượng.

    Args:
        point (QualityPlansListPoint | Unset):
        product_id (UUID | Unset):
        include_inactive (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[InspectionPlanDto]]
     """


    kwargs = _get_kwargs(
        point=point,
product_id=product_id,
include_inactive=include_inactive,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    point: QualityPlansListPoint | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    include_inactive: bool | Unset = False,

) -> list[InspectionPlanDto] | None:
    """ Danh sách kế hoạch kiểm tra chất lượng.

    Args:
        point (QualityPlansListPoint | Unset):
        product_id (UUID | Unset):
        include_inactive (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[InspectionPlanDto]
     """


    return sync_detailed(
        client=client,
point=point,
product_id=product_id,
include_inactive=include_inactive,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    point: QualityPlansListPoint | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    include_inactive: bool | Unset = False,

) -> Response[list[InspectionPlanDto]]:
    """ Danh sách kế hoạch kiểm tra chất lượng.

    Args:
        point (QualityPlansListPoint | Unset):
        product_id (UUID | Unset):
        include_inactive (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[InspectionPlanDto]]
     """


    kwargs = _get_kwargs(
        point=point,
product_id=product_id,
include_inactive=include_inactive,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    point: QualityPlansListPoint | Unset = UNSET,
    product_id: UUID | Unset = UNSET,
    include_inactive: bool | Unset = False,

) -> list[InspectionPlanDto] | None:
    """ Danh sách kế hoạch kiểm tra chất lượng.

    Args:
        point (QualityPlansListPoint | Unset):
        product_id (UUID | Unset):
        include_inactive (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[InspectionPlanDto]
     """


    return (await asyncio_detailed(
        client=client,
point=point,
product_id=product_id,
include_inactive=include_inactive,

    )).parsed
