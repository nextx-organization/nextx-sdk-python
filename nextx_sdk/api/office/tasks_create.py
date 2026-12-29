from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.office_create_task_request import OfficeCreateTaskRequest
from ...models.problem_details import ProblemDetails
from ...models.task_mutation_result_dto import TaskMutationResultDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: OfficeCreateTaskRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/office/tasks",
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ProblemDetails | TaskMutationResultDto | None:
    if response.status_code == 200:
        response_200 = TaskMutationResultDto.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = TaskMutationResultDto.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ProblemDetails | TaskMutationResultDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OfficeCreateTaskRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | ProblemDetails | TaskMutationResultDto]:
    """ Tạo việc. Khoá cần thêm quyền office.task.create hoặc office.task.manage, thiếu thì trả 403. Người
    làm đang quá tải thì việc vẫn được lưu, kèm cảnh báo ở warning.

    Args:
        idempotency_key (str | Unset):
        body (OfficeCreateTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails | TaskMutationResultDto]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OfficeCreateTaskRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | ProblemDetails | TaskMutationResultDto | None:
    """ Tạo việc. Khoá cần thêm quyền office.task.create hoặc office.task.manage, thiếu thì trả 403. Người
    làm đang quá tải thì việc vẫn được lưu, kèm cảnh báo ở warning.

    Args:
        idempotency_key (str | Unset):
        body (OfficeCreateTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails | TaskMutationResultDto
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OfficeCreateTaskRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | ProblemDetails | TaskMutationResultDto]:
    """ Tạo việc. Khoá cần thêm quyền office.task.create hoặc office.task.manage, thiếu thì trả 403. Người
    làm đang quá tải thì việc vẫn được lưu, kèm cảnh báo ở warning.

    Args:
        idempotency_key (str | Unset):
        body (OfficeCreateTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails | TaskMutationResultDto]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OfficeCreateTaskRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Any | ProblemDetails | TaskMutationResultDto | None:
    """ Tạo việc. Khoá cần thêm quyền office.task.create hoặc office.task.manage, thiếu thì trả 403. Người
    làm đang quá tải thì việc vẫn được lưu, kèm cảnh báo ở warning.

    Args:
        idempotency_key (str | Unset):
        body (OfficeCreateTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails | TaskMutationResultDto
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
