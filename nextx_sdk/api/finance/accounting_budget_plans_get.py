from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.budget_plan_grid_dto import BudgetPlanGridDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    branch_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_api_version, Unset):
        headers["X-Api-Version"] = x_api_version



    

    params: dict[str, Any] = {}

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/budget-plans/{id}".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BudgetPlanGridDto | None:
    if response.status_code == 200:
        response_200 = BudgetPlanGridDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BudgetPlanGridDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[BudgetPlanGridDto]:
    """ Chi tiết một kế hoạch ngân sách.

    Args:
        id (UUID):
        branch_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BudgetPlanGridDto]
     """


    kwargs = _get_kwargs(
        id=id,
branch_id=branch_id,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> BudgetPlanGridDto | None:
    """ Chi tiết một kế hoạch ngân sách.

    Args:
        id (UUID):
        branch_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BudgetPlanGridDto
     """


    return sync_detailed(
        id=id,
client=client,
branch_id=branch_id,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[BudgetPlanGridDto]:
    """ Chi tiết một kế hoạch ngân sách.

    Args:
        id (UUID):
        branch_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BudgetPlanGridDto]
     """


    kwargs = _get_kwargs(
        id=id,
branch_id=branch_id,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> BudgetPlanGridDto | None:
    """ Chi tiết một kế hoạch ngân sách.

    Args:
        id (UUID):
        branch_id (UUID | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BudgetPlanGridDto
     """


    return (await asyncio_detailed(
        id=id,
client=client,
branch_id=branch_id,
x_api_version=x_api_version,

    )).parsed
