from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.contract_summary_dto_paged_result import ContractSummaryDtoPagedResult
from ...models.contracts_list_exclude_contract_type import check_contracts_list_exclude_contract_type
from ...models.contracts_list_exclude_contract_type import ContractsListExcludeContractType
from ...models.contracts_list_reference_type import check_contracts_list_reference_type
from ...models.contracts_list_reference_type import ContractsListReferenceType
from ...models.contracts_list_signing_method import check_contracts_list_signing_method
from ...models.contracts_list_signing_method import ContractsListSigningMethod
from ...models.contracts_list_status import check_contracts_list_status
from ...models.contracts_list_status import ContractsListStatus
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    page: int | Unset = 1,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    status: ContractsListStatus | Unset = UNSET,
    reference_type: ContractsListReferenceType | Unset = UNSET,
    signing_method: ContractsListSigningMethod | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    profile_template_code: str | Unset = UNSET,
    exclude_contract_type: ContractsListExcludeContractType | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    params["keyword"] = keyword

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_reference_type: str | Unset = UNSET
    if not isinstance(reference_type, Unset):
        json_reference_type = reference_type

    params["referenceType"] = json_reference_type

    json_signing_method: str | Unset = UNSET
    if not isinstance(signing_method, Unset):
        json_signing_method = signing_method

    params["signingMethod"] = json_signing_method

    json_created_by: str | Unset = UNSET
    if not isinstance(created_by, Unset):
        json_created_by = str(created_by)
    params["createdBy"] = json_created_by

    params["profileTemplateCode"] = profile_template_code

    json_exclude_contract_type: str | Unset = UNSET
    if not isinstance(exclude_contract_type, Unset):
        json_exclude_contract_type = exclude_contract_type

    params["excludeContractType"] = json_exclude_contract_type


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/contract/contracts",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ContractSummaryDtoPagedResult | None:
    if response.status_code == 200:
        response_200 = ContractSummaryDtoPagedResult.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ContractSummaryDtoPagedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    status: ContractsListStatus | Unset = UNSET,
    reference_type: ContractsListReferenceType | Unset = UNSET,
    signing_method: ContractsListSigningMethod | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    profile_template_code: str | Unset = UNSET,
    exclude_contract_type: ContractsListExcludeContractType | Unset = UNSET,

) -> Response[ContractSummaryDtoPagedResult]:
    """ Danh sách hợp đồng điện tử, tìm theo số hợp đồng hoặc thông tin các bên, lọc theo trạng thái và
    nguồn.

    Args:
        page (int | Unset):  Default: 1.
        page_number (int | Unset):
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        status (ContractsListStatus | Unset):
        reference_type (ContractsListReferenceType | Unset):
        signing_method (ContractsListSigningMethod | Unset):
        created_by (UUID | Unset):
        profile_template_code (str | Unset):
        exclude_contract_type (ContractsListExcludeContractType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        page=page,
page_number=page_number,
page_size=page_size,
keyword=keyword,
status=status,
reference_type=reference_type,
signing_method=signing_method,
created_by=created_by,
profile_template_code=profile_template_code,
exclude_contract_type=exclude_contract_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    status: ContractsListStatus | Unset = UNSET,
    reference_type: ContractsListReferenceType | Unset = UNSET,
    signing_method: ContractsListSigningMethod | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    profile_template_code: str | Unset = UNSET,
    exclude_contract_type: ContractsListExcludeContractType | Unset = UNSET,

) -> ContractSummaryDtoPagedResult | None:
    """ Danh sách hợp đồng điện tử, tìm theo số hợp đồng hoặc thông tin các bên, lọc theo trạng thái và
    nguồn.

    Args:
        page (int | Unset):  Default: 1.
        page_number (int | Unset):
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        status (ContractsListStatus | Unset):
        reference_type (ContractsListReferenceType | Unset):
        signing_method (ContractsListSigningMethod | Unset):
        created_by (UUID | Unset):
        profile_template_code (str | Unset):
        exclude_contract_type (ContractsListExcludeContractType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractSummaryDtoPagedResult
     """


    return sync_detailed(
        client=client,
page=page,
page_number=page_number,
page_size=page_size,
keyword=keyword,
status=status,
reference_type=reference_type,
signing_method=signing_method,
created_by=created_by,
profile_template_code=profile_template_code,
exclude_contract_type=exclude_contract_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    status: ContractsListStatus | Unset = UNSET,
    reference_type: ContractsListReferenceType | Unset = UNSET,
    signing_method: ContractsListSigningMethod | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    profile_template_code: str | Unset = UNSET,
    exclude_contract_type: ContractsListExcludeContractType | Unset = UNSET,

) -> Response[ContractSummaryDtoPagedResult]:
    """ Danh sách hợp đồng điện tử, tìm theo số hợp đồng hoặc thông tin các bên, lọc theo trạng thái và
    nguồn.

    Args:
        page (int | Unset):  Default: 1.
        page_number (int | Unset):
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        status (ContractsListStatus | Unset):
        reference_type (ContractsListReferenceType | Unset):
        signing_method (ContractsListSigningMethod | Unset):
        created_by (UUID | Unset):
        profile_template_code (str | Unset):
        exclude_contract_type (ContractsListExcludeContractType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractSummaryDtoPagedResult]
     """


    kwargs = _get_kwargs(
        page=page,
page_number=page_number,
page_size=page_size,
keyword=keyword,
status=status,
reference_type=reference_type,
signing_method=signing_method,
created_by=created_by,
profile_template_code=profile_template_code,
exclude_contract_type=exclude_contract_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = 1,
    page_number: int | Unset = UNSET,
    page_size: int | Unset = 20,
    keyword: str | Unset = UNSET,
    status: ContractsListStatus | Unset = UNSET,
    reference_type: ContractsListReferenceType | Unset = UNSET,
    signing_method: ContractsListSigningMethod | Unset = UNSET,
    created_by: UUID | Unset = UNSET,
    profile_template_code: str | Unset = UNSET,
    exclude_contract_type: ContractsListExcludeContractType | Unset = UNSET,

) -> ContractSummaryDtoPagedResult | None:
    """ Danh sách hợp đồng điện tử, tìm theo số hợp đồng hoặc thông tin các bên, lọc theo trạng thái và
    nguồn.

    Args:
        page (int | Unset):  Default: 1.
        page_number (int | Unset):
        page_size (int | Unset):  Default: 20.
        keyword (str | Unset):
        status (ContractsListStatus | Unset):
        reference_type (ContractsListReferenceType | Unset):
        signing_method (ContractsListSigningMethod | Unset):
        created_by (UUID | Unset):
        profile_template_code (str | Unset):
        exclude_contract_type (ContractsListExcludeContractType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractSummaryDtoPagedResult
     """


    return (await asyncio_detailed(
        client=client,
page=page,
page_number=page_number,
page_size=page_size,
keyword=keyword,
status=status,
reference_type=reference_type,
signing_method=signing_method,
created_by=created_by,
profile_template_code=profile_template_code,
exclude_contract_type=exclude_contract_type,

    )).parsed
