from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.budget_vs_actual_report_dto import BudgetVsActualReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    plan_id: UUID,
    *,
    branch_id: UUID | Unset = UNSET,
    period: str | Unset = UNSET,
    month: int | Unset = UNSET,
    quarter: int | Unset = UNSET,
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

    params["period"] = period

    params["month"] = month

    params["quarter"] = quarter


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/finance/accounting/budget-reports/{plan_id}".format(plan_id=quote(str(plan_id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BudgetVsActualReportDto | None:
    if response.status_code == 200:
        response_200 = BudgetVsActualReportDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BudgetVsActualReportDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    period: str | Unset = UNSET,
    month: int | Unset = UNSET,
    quarter: int | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[BudgetVsActualReportDto]:
    """ So thực tế với kế hoạch ngân sách theo tháng, quý hoặc cả kỳ.

    Args:
        plan_id (UUID):
        branch_id (UUID | Unset):
        period (str | Unset):
        month (int | Unset):
        quarter (int | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BudgetVsActualReportDto]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
branch_id=branch_id,
period=period,
month=month,
quarter=quarter,
x_api_version=x_api_version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    plan_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    period: str | Unset = UNSET,
    month: int | Unset = UNSET,
    quarter: int | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> BudgetVsActualReportDto | None:
    """ So thực tế với kế hoạch ngân sách theo tháng, quý hoặc cả kỳ.

    Args:
        plan_id (UUID):
        branch_id (UUID | Unset):
        period (str | Unset):
        month (int | Unset):
        quarter (int | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BudgetVsActualReportDto
     """


    return sync_detailed(
        plan_id=plan_id,
client=client,
branch_id=branch_id,
period=period,
month=month,
quarter=quarter,
x_api_version=x_api_version,

    ).parsed

async def asyncio_detailed(
    plan_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    period: str | Unset = UNSET,
    month: int | Unset = UNSET,
    quarter: int | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> Response[BudgetVsActualReportDto]:
    """ So thực tế với kế hoạch ngân sách theo tháng, quý hoặc cả kỳ.

    Args:
        plan_id (UUID):
        branch_id (UUID | Unset):
        period (str | Unset):
        month (int | Unset):
        quarter (int | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BudgetVsActualReportDto]
     """


    kwargs = _get_kwargs(
        plan_id=plan_id,
branch_id=branch_id,
period=period,
month=month,
quarter=quarter,
x_api_version=x_api_version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    plan_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    branch_id: UUID | Unset = UNSET,
    period: str | Unset = UNSET,
    month: int | Unset = UNSET,
    quarter: int | Unset = UNSET,
    x_api_version: str | Unset = UNSET,

) -> BudgetVsActualReportDto | None:
    """ So thực tế với kế hoạch ngân sách theo tháng, quý hoặc cả kỳ.

    Args:
        plan_id (UUID):
        branch_id (UUID | Unset):
        period (str | Unset):
        month (int | Unset):
        quarter (int | Unset):
        x_api_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BudgetVsActualReportDto
     """


    return (await asyncio_detailed(
        plan_id=plan_id,
client=client,
branch_id=branch_id,
period=period,
month=month,
quarter=quarter,
x_api_version=x_api_version,

    )).parsed
