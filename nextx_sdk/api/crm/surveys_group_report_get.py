from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.survey_group_report_dto import SurveyGroupReportDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    id: UUID,
    *,
    from_: datetime.date,
    to: datetime.date,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    json_branch_id: str | Unset = UNSET
    if not isinstance(branch_id, Unset):
        json_branch_id = str(branch_id)
    params["branchId"] = json_branch_id

    json_assignee_id: str | Unset = UNSET
    if not isinstance(assignee_id, Unset):
        json_assignee_id = str(assignee_id)
    params["assigneeId"] = json_assignee_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/crm/surveys/{id}/group-report".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | SurveyGroupReportDto | None:
    if response.status_code == 200:
        response_200 = SurveyGroupReportDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | SurveyGroupReportDto]:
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
    from_: datetime.date,
    to: datetime.date,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | SurveyGroupReportDto]:
    """ Kết quả khảo sát gửi vào nhóm chat, theo chi nhánh và người phụ trách.

    Args:
        id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SurveyGroupReportDto]
     """


    kwargs = _get_kwargs(
        id=id,
from_=from_,
to=to,
branch_id=branch_id,
assignee_id=assignee_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,

) -> ProblemDetails | SurveyGroupReportDto | None:
    """ Kết quả khảo sát gửi vào nhóm chat, theo chi nhánh và người phụ trách.

    Args:
        id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SurveyGroupReportDto
     """


    return sync_detailed(
        id=id,
client=client,
from_=from_,
to=to,
branch_id=branch_id,
assignee_id=assignee_id,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,

) -> Response[ProblemDetails | SurveyGroupReportDto]:
    """ Kết quả khảo sát gửi vào nhóm chat, theo chi nhánh và người phụ trách.

    Args:
        id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SurveyGroupReportDto]
     """


    kwargs = _get_kwargs(
        id=id,
from_=from_,
to=to,
branch_id=branch_id,
assignee_id=assignee_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.date,
    to: datetime.date,
    branch_id: UUID | Unset = UNSET,
    assignee_id: UUID | Unset = UNSET,

) -> ProblemDetails | SurveyGroupReportDto | None:
    """ Kết quả khảo sát gửi vào nhóm chat, theo chi nhánh và người phụ trách.

    Args:
        id (UUID):
        from_ (datetime.date):
        to (datetime.date):
        branch_id (UUID | Unset):
        assignee_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SurveyGroupReportDto
     """


    return (await asyncio_detailed(
        id=id,
client=client,
from_=from_,
to=to,
branch_id=branch_id,
assignee_id=assignee_id,

    )).parsed
