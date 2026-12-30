from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.problem_details import ProblemDetails
from ...models.upsert_integration_contact_request import UpsertIntegrationContactRequest
from ...models.upsert_integration_contact_result_dto import UpsertIntegrationContactResultDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    phone: str,
    *,
    body: UpsertIntegrationContactRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/crm/integrations/contacts/by-phone/{phone}".format(phone=quote(str(phone), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | UpsertIntegrationContactResultDto | None:
    if response.status_code == 200:
        response_200 = UpsertIntegrationContactResultDto.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ProblemDetails | UpsertIntegrationContactResultDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    phone: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIntegrationContactRequest | Unset = UNSET,

) -> Response[ProblemDetails | UpsertIntegrationContactResultDto]:
    """ Cập nhật khách theo số điện thoại. Trường nào gửi thì ghi đè, trường không gửi giữ nguyên.

    Args:
        phone (str):
        body (UpsertIntegrationContactRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UpsertIntegrationContactResultDto]
     """


    kwargs = _get_kwargs(
        phone=phone,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    phone: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIntegrationContactRequest | Unset = UNSET,

) -> ProblemDetails | UpsertIntegrationContactResultDto | None:
    """ Cập nhật khách theo số điện thoại. Trường nào gửi thì ghi đè, trường không gửi giữ nguyên.

    Args:
        phone (str):
        body (UpsertIntegrationContactRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UpsertIntegrationContactResultDto
     """


    return sync_detailed(
        phone=phone,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    phone: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIntegrationContactRequest | Unset = UNSET,

) -> Response[ProblemDetails | UpsertIntegrationContactResultDto]:
    """ Cập nhật khách theo số điện thoại. Trường nào gửi thì ghi đè, trường không gửi giữ nguyên.

    Args:
        phone (str):
        body (UpsertIntegrationContactRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UpsertIntegrationContactResultDto]
     """


    kwargs = _get_kwargs(
        phone=phone,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    phone: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpsertIntegrationContactRequest | Unset = UNSET,

) -> ProblemDetails | UpsertIntegrationContactResultDto | None:
    """ Cập nhật khách theo số điện thoại. Trường nào gửi thì ghi đè, trường không gửi giữ nguyên.

    Args:
        phone (str):
        body (UpsertIntegrationContactRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UpsertIntegrationContactResultDto
     """


    return (await asyncio_detailed(
        phone=phone,
client=client,
body=body,

    )).parsed
