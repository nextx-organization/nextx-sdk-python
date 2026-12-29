from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contact_app_fields_result import ContactAppFieldsResult
from ...models.contacts_controller_set_app_fields_request import ContactsControllerSetAppFieldsRequest
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: ContactsControllerSetAppFieldsRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/crm/contacts/{id}/app-fields".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ContactAppFieldsResult | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = ContactAppFieldsResult.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails.from_dict(response.json())



        return response_400

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ContactAppFieldsResult | ProblemDetails]:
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
    body: ContactsControllerSetAppFieldsRequest | Unset = UNSET,

) -> Response[ContactAppFieldsResult | ProblemDetails]:
    """ Ứng dụng ghi giá trị trường của chính nó lên hồ sơ khách. Chỉ dùng được bằng token của ứng dụng; gửi
    null để xoá giá trị.

    Args:
        id (UUID):
        body (ContactsControllerSetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactAppFieldsResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ContactsControllerSetAppFieldsRequest | Unset = UNSET,

) -> ContactAppFieldsResult | ProblemDetails | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên hồ sơ khách. Chỉ dùng được bằng token của ứng dụng; gửi
    null để xoá giá trị.

    Args:
        id (UUID):
        body (ContactsControllerSetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactAppFieldsResult | ProblemDetails
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ContactsControllerSetAppFieldsRequest | Unset = UNSET,

) -> Response[ContactAppFieldsResult | ProblemDetails]:
    """ Ứng dụng ghi giá trị trường của chính nó lên hồ sơ khách. Chỉ dùng được bằng token của ứng dụng; gửi
    null để xoá giá trị.

    Args:
        id (UUID):
        body (ContactsControllerSetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContactAppFieldsResult | ProblemDetails]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ContactsControllerSetAppFieldsRequest | Unset = UNSET,

) -> ContactAppFieldsResult | ProblemDetails | None:
    """ Ứng dụng ghi giá trị trường của chính nó lên hồ sơ khách. Chỉ dùng được bằng token của ứng dụng; gửi
    null để xoá giá trị.

    Args:
        id (UUID):
        body (ContactsControllerSetAppFieldsRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContactAppFieldsResult | ProblemDetails
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
