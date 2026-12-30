from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.paged_result_of_training_enrollment_dto import PagedResultOfTrainingEnrollmentDto
from ...models.training_enrollments_by_employee_get_status import check_training_enrollments_by_employee_get_status
from ...models.training_enrollments_by_employee_get_status import TrainingEnrollmentsByEmployeeGetStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    employee_id: UUID,
    *,
    status: TrainingEnrollmentsByEmployeeGetStatus | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["page"] = page

    params["pageSize"] = page_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/hrm/training/enrollments/by-employee/{employee_id}".format(employee_id=quote(str(employee_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PagedResultOfTrainingEnrollmentDto | None:
    if response.status_code == 200:
        response_200 = PagedResultOfTrainingEnrollmentDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PagedResultOfTrainingEnrollmentDto]:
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
    status: TrainingEnrollmentsByEmployeeGetStatus | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfTrainingEnrollmentDto]:
    """ Các khoá đào tạo của một nhân viên.

    Args:
        employee_id (UUID):
        status (TrainingEnrollmentsByEmployeeGetStatus | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTrainingEnrollmentDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
page=page,
page_size=page_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: TrainingEnrollmentsByEmployeeGetStatus | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfTrainingEnrollmentDto | None:
    """ Các khoá đào tạo của một nhân viên.

    Args:
        employee_id (UUID):
        status (TrainingEnrollmentsByEmployeeGetStatus | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTrainingEnrollmentDto
     """


    return sync_detailed(
        employee_id=employee_id,
client=client,
status=status,
page=page,
page_size=page_size,

    ).parsed

async def asyncio_detailed(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: TrainingEnrollmentsByEmployeeGetStatus | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> Response[PagedResultOfTrainingEnrollmentDto]:
    """ Các khoá đào tạo của một nhân viên.

    Args:
        employee_id (UUID):
        status (TrainingEnrollmentsByEmployeeGetStatus | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PagedResultOfTrainingEnrollmentDto]
     """


    kwargs = _get_kwargs(
        employee_id=employee_id,
status=status,
page=page,
page_size=page_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    employee_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    status: TrainingEnrollmentsByEmployeeGetStatus | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 20,

) -> PagedResultOfTrainingEnrollmentDto | None:
    """ Các khoá đào tạo của một nhân viên.

    Args:
        employee_id (UUID):
        status (TrainingEnrollmentsByEmployeeGetStatus | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PagedResultOfTrainingEnrollmentDto
     """


    return (await asyncio_detailed(
        employee_id=employee_id,
client=client,
status=status,
page=page,
page_size=page_size,

    )).parsed
