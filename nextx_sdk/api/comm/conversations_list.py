from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.conversations_list_channel_type import check_conversations_list_channel_type
from ...models.conversations_list_channel_type import ConversationsListChannelType
from ...models.conversations_list_channel_types_item import check_conversations_list_channel_types_item
from ...models.conversations_list_channel_types_item import ConversationsListChannelTypesItem
from ...models.conversations_list_kind import check_conversations_list_kind
from ...models.conversations_list_kind import ConversationsListKind
from ...models.conversations_list_sales_stage import check_conversations_list_sales_stage
from ...models.conversations_list_sales_stage import ConversationsListSalesStage
from ...models.conversations_list_status import check_conversations_list_status
from ...models.conversations_list_status import ConversationsListStatus
from ...models.conversations_list_statuses_item import check_conversations_list_statuses_item
from ...models.conversations_list_statuses_item import ConversationsListStatusesItem
from ...models.cursor_result_of_conversation_summary_dto import CursorResultOfConversationSummaryDto
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    *,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
    channel_type: ConversationsListChannelType | Unset = UNSET,
    channel_types: list[ConversationsListChannelTypesItem] | Unset = UNSET,
    status: ConversationsListStatus | Unset = UNSET,
    statuses: list[ConversationsListStatusesItem] | Unset = UNSET,
    assigned_to: list[str] | Unset = UNSET,
    search: str | Unset = UNSET,
    tag_ids: list[UUID] | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,
    channel_account_id: UUID | Unset = UNSET,
    channel_account_ids: list[UUID] | Unset = UNSET,
    unread_only: bool | Unset = False,
    ads_only: bool | Unset = False,
    comment_filter: str | Unset = UNSET,
    kind: ConversationsListKind | Unset = UNSET,
    deal_status: str | Unset = UNSET,
    sales_stage: ConversationsListSalesStage | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    ad_id: str | Unset = UNSET,
    f: str | Unset = UNSET,
    with_total: bool | Unset = False,
    phone: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["limit"] = limit

    json_channel_type: str | Unset = UNSET
    if not isinstance(channel_type, Unset):
        json_channel_type = channel_type

    params["channelType"] = json_channel_type

    json_channel_types: list[str] | Unset = UNSET
    if not isinstance(channel_types, Unset):
        json_channel_types = []
        for channel_types_item_data in channel_types:
            channel_types_item: str = channel_types_item_data
            json_channel_types.append(channel_types_item)


    params["channelTypes"] = json_channel_types

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = []
        for statuses_item_data in statuses:
            statuses_item: str = statuses_item_data
            json_statuses.append(statuses_item)


    params["statuses"] = json_statuses

    json_assigned_to: list[str] | Unset = UNSET
    if not isinstance(assigned_to, Unset):
        json_assigned_to = assigned_to


    params["assignedTo"] = json_assigned_to

    params["search"] = search

    json_tag_ids: list[str] | Unset = UNSET
    if not isinstance(tag_ids, Unset):
        json_tag_ids = []
        for tag_ids_item_data in tag_ids:
            tag_ids_item = str(tag_ids_item_data)
            json_tag_ids.append(tag_ids_item)


    params["tagIds"] = json_tag_ids

    json_crm_contact_id: str | Unset = UNSET
    if not isinstance(crm_contact_id, Unset):
        json_crm_contact_id = str(crm_contact_id)
    params["crmContactId"] = json_crm_contact_id

    json_channel_account_id: str | Unset = UNSET
    if not isinstance(channel_account_id, Unset):
        json_channel_account_id = str(channel_account_id)
    params["channelAccountId"] = json_channel_account_id

    json_channel_account_ids: list[str] | Unset = UNSET
    if not isinstance(channel_account_ids, Unset):
        json_channel_account_ids = []
        for channel_account_ids_item_data in channel_account_ids:
            channel_account_ids_item = str(channel_account_ids_item_data)
            json_channel_account_ids.append(channel_account_ids_item)


    params["channelAccountIds"] = json_channel_account_ids

    params["unreadOnly"] = unread_only

    params["adsOnly"] = ads_only

    params["commentFilter"] = comment_filter

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    params["dealStatus"] = deal_status

    json_sales_stage: str | Unset = UNSET
    if not isinstance(sales_stage, Unset):
        json_sales_stage = sales_stage

    params["salesStage"] = json_sales_stage

    json_created_from: str | Unset = UNSET
    if not isinstance(created_from, Unset):
        json_created_from = created_from.isoformat()
    params["createdFrom"] = json_created_from

    json_created_to: str | Unset = UNSET
    if not isinstance(created_to, Unset):
        json_created_to = created_to.isoformat()
    params["createdTo"] = json_created_to

    params["adId"] = ad_id

    params["f"] = f

    params["withTotal"] = with_total

    params["phone"] = phone


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/comm/conversations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CursorResultOfConversationSummaryDto | None:
    if response.status_code == 200:
        response_200 = CursorResultOfConversationSummaryDto.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CursorResultOfConversationSummaryDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
    channel_type: ConversationsListChannelType | Unset = UNSET,
    channel_types: list[ConversationsListChannelTypesItem] | Unset = UNSET,
    status: ConversationsListStatus | Unset = UNSET,
    statuses: list[ConversationsListStatusesItem] | Unset = UNSET,
    assigned_to: list[str] | Unset = UNSET,
    search: str | Unset = UNSET,
    tag_ids: list[UUID] | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,
    channel_account_id: UUID | Unset = UNSET,
    channel_account_ids: list[UUID] | Unset = UNSET,
    unread_only: bool | Unset = False,
    ads_only: bool | Unset = False,
    comment_filter: str | Unset = UNSET,
    kind: ConversationsListKind | Unset = UNSET,
    deal_status: str | Unset = UNSET,
    sales_stage: ConversationsListSalesStage | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    ad_id: str | Unset = UNSET,
    f: str | Unset = UNSET,
    with_total: bool | Unset = False,
    phone: str | Unset = UNSET,

) -> Response[CursorResultOfConversationSummaryDto]:
    """ Danh sách hội thoại (cursor pagination)

     Trả về danh sách hội thoại của workspace, sắp xếp theo tin nhắn mới nhất. MẶC ĐỊNH chỉ trả hội thoại
    TIN NHẮN (Kind=Message) — hội thoại BÌNH LUẬN (Kind=Comment) KHÔNG hiện trong inbox (được quản lý ở
    màn "Bài viết"). Truyền kind=Comment tường minh nếu cần liệt kê hội thoại bình luận. Hỗ trợ filter
    theo channel, status, agent, và tìm kiếm theo tên liên hệ. Đặt adsOnly=true để chỉ lấy hội thoại đến
    từ quảng cáo Facebook (Click-to-Messenger) — mỗi item kèm adContext (mẫu quảng cáo). commentFilter
    (phễu bình luận, tự ép Kind=Comment): unanswered (chưa reply Out) | has_phone (có SĐT) | potential
    (ý định mua) | complaint (khiếu nại) | leads (có SĐT HOẶC ý định mua) | no_private_reply (luồng bài
    viết còn ít nhất 1 cụm chưa nhắn riêng). Mỗi item comment kèm extractedPhone, commentIntent,
    commentHandlingStatus. dealStatus (None|Won|Lost): lọc hội thoại theo trạng thái chốt đơn.
    salesStage (None|New|Consulting|Quoted|Won|Lost): lọc theo giai đoạn phễu bán hàng.
    createdFrom/createdTo: lọc theo thời điểm tạo hội thoại [from, to) — drill-down theo ngày từ
    dashboard. channelAccountId: lọc theo MỘT nguồn (page/OA/shop). channelAccountIds: lọc NHIỀU nguồn
    cùng lúc (lặp query string ?channelAccountIds=..&channelAccountIds=..) — trả hội thoại thuộc BẤT KỲ
    nguồn nào được chọn; gộp UNION với channelAccountId nếu truyền cả hai. channelTypes: lọc NHIỀU loại
    kênh cùng lúc (?channelTypes=Facebook&channelTypes=ZaloOa) — UNION với channelType. statuses: lọc
    NHIỀU trạng thái cùng lúc — UNION với status. assignedTo: nhận NHIỀU token
    (?assignedTo=me&assignedTo=<agentId>) — mỗi token me/unassigned/agentId, kết hợp OR; 1 giá trị vẫn
    chạy như cũ. adId: drill-down ĐÚNG 1 mẫu quảng cáo (khớp comm_conversation_attributions.ad_id) — hẹp
    hơn adsOnly, truyền cùng lúc thì AND.

    Args:
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.
        channel_type (ConversationsListChannelType | Unset):
        channel_types (list[ConversationsListChannelTypesItem] | Unset):
        status (ConversationsListStatus | Unset):
        statuses (list[ConversationsListStatusesItem] | Unset):
        assigned_to (list[str] | Unset):
        search (str | Unset):
        tag_ids (list[UUID] | Unset):
        crm_contact_id (UUID | Unset):
        channel_account_id (UUID | Unset):
        channel_account_ids (list[UUID] | Unset):
        unread_only (bool | Unset):  Default: False.
        ads_only (bool | Unset):  Default: False.
        comment_filter (str | Unset):
        kind (ConversationsListKind | Unset):
        deal_status (str | Unset):
        sales_stage (ConversationsListSalesStage | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        ad_id (str | Unset):
        f (str | Unset):
        with_total (bool | Unset):  Default: False.
        phone (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CursorResultOfConversationSummaryDto]
     """


    kwargs = _get_kwargs(
        cursor=cursor,
limit=limit,
channel_type=channel_type,
channel_types=channel_types,
status=status,
statuses=statuses,
assigned_to=assigned_to,
search=search,
tag_ids=tag_ids,
crm_contact_id=crm_contact_id,
channel_account_id=channel_account_id,
channel_account_ids=channel_account_ids,
unread_only=unread_only,
ads_only=ads_only,
comment_filter=comment_filter,
kind=kind,
deal_status=deal_status,
sales_stage=sales_stage,
created_from=created_from,
created_to=created_to,
ad_id=ad_id,
f=f,
with_total=with_total,
phone=phone,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
    channel_type: ConversationsListChannelType | Unset = UNSET,
    channel_types: list[ConversationsListChannelTypesItem] | Unset = UNSET,
    status: ConversationsListStatus | Unset = UNSET,
    statuses: list[ConversationsListStatusesItem] | Unset = UNSET,
    assigned_to: list[str] | Unset = UNSET,
    search: str | Unset = UNSET,
    tag_ids: list[UUID] | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,
    channel_account_id: UUID | Unset = UNSET,
    channel_account_ids: list[UUID] | Unset = UNSET,
    unread_only: bool | Unset = False,
    ads_only: bool | Unset = False,
    comment_filter: str | Unset = UNSET,
    kind: ConversationsListKind | Unset = UNSET,
    deal_status: str | Unset = UNSET,
    sales_stage: ConversationsListSalesStage | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    ad_id: str | Unset = UNSET,
    f: str | Unset = UNSET,
    with_total: bool | Unset = False,
    phone: str | Unset = UNSET,

) -> CursorResultOfConversationSummaryDto | None:
    """ Danh sách hội thoại (cursor pagination)

     Trả về danh sách hội thoại của workspace, sắp xếp theo tin nhắn mới nhất. MẶC ĐỊNH chỉ trả hội thoại
    TIN NHẮN (Kind=Message) — hội thoại BÌNH LUẬN (Kind=Comment) KHÔNG hiện trong inbox (được quản lý ở
    màn "Bài viết"). Truyền kind=Comment tường minh nếu cần liệt kê hội thoại bình luận. Hỗ trợ filter
    theo channel, status, agent, và tìm kiếm theo tên liên hệ. Đặt adsOnly=true để chỉ lấy hội thoại đến
    từ quảng cáo Facebook (Click-to-Messenger) — mỗi item kèm adContext (mẫu quảng cáo). commentFilter
    (phễu bình luận, tự ép Kind=Comment): unanswered (chưa reply Out) | has_phone (có SĐT) | potential
    (ý định mua) | complaint (khiếu nại) | leads (có SĐT HOẶC ý định mua) | no_private_reply (luồng bài
    viết còn ít nhất 1 cụm chưa nhắn riêng). Mỗi item comment kèm extractedPhone, commentIntent,
    commentHandlingStatus. dealStatus (None|Won|Lost): lọc hội thoại theo trạng thái chốt đơn.
    salesStage (None|New|Consulting|Quoted|Won|Lost): lọc theo giai đoạn phễu bán hàng.
    createdFrom/createdTo: lọc theo thời điểm tạo hội thoại [from, to) — drill-down theo ngày từ
    dashboard. channelAccountId: lọc theo MỘT nguồn (page/OA/shop). channelAccountIds: lọc NHIỀU nguồn
    cùng lúc (lặp query string ?channelAccountIds=..&channelAccountIds=..) — trả hội thoại thuộc BẤT KỲ
    nguồn nào được chọn; gộp UNION với channelAccountId nếu truyền cả hai. channelTypes: lọc NHIỀU loại
    kênh cùng lúc (?channelTypes=Facebook&channelTypes=ZaloOa) — UNION với channelType. statuses: lọc
    NHIỀU trạng thái cùng lúc — UNION với status. assignedTo: nhận NHIỀU token
    (?assignedTo=me&assignedTo=<agentId>) — mỗi token me/unassigned/agentId, kết hợp OR; 1 giá trị vẫn
    chạy như cũ. adId: drill-down ĐÚNG 1 mẫu quảng cáo (khớp comm_conversation_attributions.ad_id) — hẹp
    hơn adsOnly, truyền cùng lúc thì AND.

    Args:
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.
        channel_type (ConversationsListChannelType | Unset):
        channel_types (list[ConversationsListChannelTypesItem] | Unset):
        status (ConversationsListStatus | Unset):
        statuses (list[ConversationsListStatusesItem] | Unset):
        assigned_to (list[str] | Unset):
        search (str | Unset):
        tag_ids (list[UUID] | Unset):
        crm_contact_id (UUID | Unset):
        channel_account_id (UUID | Unset):
        channel_account_ids (list[UUID] | Unset):
        unread_only (bool | Unset):  Default: False.
        ads_only (bool | Unset):  Default: False.
        comment_filter (str | Unset):
        kind (ConversationsListKind | Unset):
        deal_status (str | Unset):
        sales_stage (ConversationsListSalesStage | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        ad_id (str | Unset):
        f (str | Unset):
        with_total (bool | Unset):  Default: False.
        phone (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CursorResultOfConversationSummaryDto
     """


    return sync_detailed(
        client=client,
cursor=cursor,
limit=limit,
channel_type=channel_type,
channel_types=channel_types,
status=status,
statuses=statuses,
assigned_to=assigned_to,
search=search,
tag_ids=tag_ids,
crm_contact_id=crm_contact_id,
channel_account_id=channel_account_id,
channel_account_ids=channel_account_ids,
unread_only=unread_only,
ads_only=ads_only,
comment_filter=comment_filter,
kind=kind,
deal_status=deal_status,
sales_stage=sales_stage,
created_from=created_from,
created_to=created_to,
ad_id=ad_id,
f=f,
with_total=with_total,
phone=phone,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
    channel_type: ConversationsListChannelType | Unset = UNSET,
    channel_types: list[ConversationsListChannelTypesItem] | Unset = UNSET,
    status: ConversationsListStatus | Unset = UNSET,
    statuses: list[ConversationsListStatusesItem] | Unset = UNSET,
    assigned_to: list[str] | Unset = UNSET,
    search: str | Unset = UNSET,
    tag_ids: list[UUID] | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,
    channel_account_id: UUID | Unset = UNSET,
    channel_account_ids: list[UUID] | Unset = UNSET,
    unread_only: bool | Unset = False,
    ads_only: bool | Unset = False,
    comment_filter: str | Unset = UNSET,
    kind: ConversationsListKind | Unset = UNSET,
    deal_status: str | Unset = UNSET,
    sales_stage: ConversationsListSalesStage | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    ad_id: str | Unset = UNSET,
    f: str | Unset = UNSET,
    with_total: bool | Unset = False,
    phone: str | Unset = UNSET,

) -> Response[CursorResultOfConversationSummaryDto]:
    """ Danh sách hội thoại (cursor pagination)

     Trả về danh sách hội thoại của workspace, sắp xếp theo tin nhắn mới nhất. MẶC ĐỊNH chỉ trả hội thoại
    TIN NHẮN (Kind=Message) — hội thoại BÌNH LUẬN (Kind=Comment) KHÔNG hiện trong inbox (được quản lý ở
    màn "Bài viết"). Truyền kind=Comment tường minh nếu cần liệt kê hội thoại bình luận. Hỗ trợ filter
    theo channel, status, agent, và tìm kiếm theo tên liên hệ. Đặt adsOnly=true để chỉ lấy hội thoại đến
    từ quảng cáo Facebook (Click-to-Messenger) — mỗi item kèm adContext (mẫu quảng cáo). commentFilter
    (phễu bình luận, tự ép Kind=Comment): unanswered (chưa reply Out) | has_phone (có SĐT) | potential
    (ý định mua) | complaint (khiếu nại) | leads (có SĐT HOẶC ý định mua) | no_private_reply (luồng bài
    viết còn ít nhất 1 cụm chưa nhắn riêng). Mỗi item comment kèm extractedPhone, commentIntent,
    commentHandlingStatus. dealStatus (None|Won|Lost): lọc hội thoại theo trạng thái chốt đơn.
    salesStage (None|New|Consulting|Quoted|Won|Lost): lọc theo giai đoạn phễu bán hàng.
    createdFrom/createdTo: lọc theo thời điểm tạo hội thoại [from, to) — drill-down theo ngày từ
    dashboard. channelAccountId: lọc theo MỘT nguồn (page/OA/shop). channelAccountIds: lọc NHIỀU nguồn
    cùng lúc (lặp query string ?channelAccountIds=..&channelAccountIds=..) — trả hội thoại thuộc BẤT KỲ
    nguồn nào được chọn; gộp UNION với channelAccountId nếu truyền cả hai. channelTypes: lọc NHIỀU loại
    kênh cùng lúc (?channelTypes=Facebook&channelTypes=ZaloOa) — UNION với channelType. statuses: lọc
    NHIỀU trạng thái cùng lúc — UNION với status. assignedTo: nhận NHIỀU token
    (?assignedTo=me&assignedTo=<agentId>) — mỗi token me/unassigned/agentId, kết hợp OR; 1 giá trị vẫn
    chạy như cũ. adId: drill-down ĐÚNG 1 mẫu quảng cáo (khớp comm_conversation_attributions.ad_id) — hẹp
    hơn adsOnly, truyền cùng lúc thì AND.

    Args:
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.
        channel_type (ConversationsListChannelType | Unset):
        channel_types (list[ConversationsListChannelTypesItem] | Unset):
        status (ConversationsListStatus | Unset):
        statuses (list[ConversationsListStatusesItem] | Unset):
        assigned_to (list[str] | Unset):
        search (str | Unset):
        tag_ids (list[UUID] | Unset):
        crm_contact_id (UUID | Unset):
        channel_account_id (UUID | Unset):
        channel_account_ids (list[UUID] | Unset):
        unread_only (bool | Unset):  Default: False.
        ads_only (bool | Unset):  Default: False.
        comment_filter (str | Unset):
        kind (ConversationsListKind | Unset):
        deal_status (str | Unset):
        sales_stage (ConversationsListSalesStage | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        ad_id (str | Unset):
        f (str | Unset):
        with_total (bool | Unset):  Default: False.
        phone (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CursorResultOfConversationSummaryDto]
     """


    kwargs = _get_kwargs(
        cursor=cursor,
limit=limit,
channel_type=channel_type,
channel_types=channel_types,
status=status,
statuses=statuses,
assigned_to=assigned_to,
search=search,
tag_ids=tag_ids,
crm_contact_id=crm_contact_id,
channel_account_id=channel_account_id,
channel_account_ids=channel_account_ids,
unread_only=unread_only,
ads_only=ads_only,
comment_filter=comment_filter,
kind=kind,
deal_status=deal_status,
sales_stage=sales_stage,
created_from=created_from,
created_to=created_to,
ad_id=ad_id,
f=f,
with_total=with_total,
phone=phone,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
    channel_type: ConversationsListChannelType | Unset = UNSET,
    channel_types: list[ConversationsListChannelTypesItem] | Unset = UNSET,
    status: ConversationsListStatus | Unset = UNSET,
    statuses: list[ConversationsListStatusesItem] | Unset = UNSET,
    assigned_to: list[str] | Unset = UNSET,
    search: str | Unset = UNSET,
    tag_ids: list[UUID] | Unset = UNSET,
    crm_contact_id: UUID | Unset = UNSET,
    channel_account_id: UUID | Unset = UNSET,
    channel_account_ids: list[UUID] | Unset = UNSET,
    unread_only: bool | Unset = False,
    ads_only: bool | Unset = False,
    comment_filter: str | Unset = UNSET,
    kind: ConversationsListKind | Unset = UNSET,
    deal_status: str | Unset = UNSET,
    sales_stage: ConversationsListSalesStage | Unset = UNSET,
    created_from: datetime.datetime | Unset = UNSET,
    created_to: datetime.datetime | Unset = UNSET,
    ad_id: str | Unset = UNSET,
    f: str | Unset = UNSET,
    with_total: bool | Unset = False,
    phone: str | Unset = UNSET,

) -> CursorResultOfConversationSummaryDto | None:
    """ Danh sách hội thoại (cursor pagination)

     Trả về danh sách hội thoại của workspace, sắp xếp theo tin nhắn mới nhất. MẶC ĐỊNH chỉ trả hội thoại
    TIN NHẮN (Kind=Message) — hội thoại BÌNH LUẬN (Kind=Comment) KHÔNG hiện trong inbox (được quản lý ở
    màn "Bài viết"). Truyền kind=Comment tường minh nếu cần liệt kê hội thoại bình luận. Hỗ trợ filter
    theo channel, status, agent, và tìm kiếm theo tên liên hệ. Đặt adsOnly=true để chỉ lấy hội thoại đến
    từ quảng cáo Facebook (Click-to-Messenger) — mỗi item kèm adContext (mẫu quảng cáo). commentFilter
    (phễu bình luận, tự ép Kind=Comment): unanswered (chưa reply Out) | has_phone (có SĐT) | potential
    (ý định mua) | complaint (khiếu nại) | leads (có SĐT HOẶC ý định mua) | no_private_reply (luồng bài
    viết còn ít nhất 1 cụm chưa nhắn riêng). Mỗi item comment kèm extractedPhone, commentIntent,
    commentHandlingStatus. dealStatus (None|Won|Lost): lọc hội thoại theo trạng thái chốt đơn.
    salesStage (None|New|Consulting|Quoted|Won|Lost): lọc theo giai đoạn phễu bán hàng.
    createdFrom/createdTo: lọc theo thời điểm tạo hội thoại [from, to) — drill-down theo ngày từ
    dashboard. channelAccountId: lọc theo MỘT nguồn (page/OA/shop). channelAccountIds: lọc NHIỀU nguồn
    cùng lúc (lặp query string ?channelAccountIds=..&channelAccountIds=..) — trả hội thoại thuộc BẤT KỲ
    nguồn nào được chọn; gộp UNION với channelAccountId nếu truyền cả hai. channelTypes: lọc NHIỀU loại
    kênh cùng lúc (?channelTypes=Facebook&channelTypes=ZaloOa) — UNION với channelType. statuses: lọc
    NHIỀU trạng thái cùng lúc — UNION với status. assignedTo: nhận NHIỀU token
    (?assignedTo=me&assignedTo=<agentId>) — mỗi token me/unassigned/agentId, kết hợp OR; 1 giá trị vẫn
    chạy như cũ. adId: drill-down ĐÚNG 1 mẫu quảng cáo (khớp comm_conversation_attributions.ad_id) — hẹp
    hơn adsOnly, truyền cùng lúc thì AND.

    Args:
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.
        channel_type (ConversationsListChannelType | Unset):
        channel_types (list[ConversationsListChannelTypesItem] | Unset):
        status (ConversationsListStatus | Unset):
        statuses (list[ConversationsListStatusesItem] | Unset):
        assigned_to (list[str] | Unset):
        search (str | Unset):
        tag_ids (list[UUID] | Unset):
        crm_contact_id (UUID | Unset):
        channel_account_id (UUID | Unset):
        channel_account_ids (list[UUID] | Unset):
        unread_only (bool | Unset):  Default: False.
        ads_only (bool | Unset):  Default: False.
        comment_filter (str | Unset):
        kind (ConversationsListKind | Unset):
        deal_status (str | Unset):
        sales_stage (ConversationsListSalesStage | Unset):
        created_from (datetime.datetime | Unset):
        created_to (datetime.datetime | Unset):
        ad_id (str | Unset):
        f (str | Unset):
        with_total (bool | Unset):  Default: False.
        phone (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CursorResultOfConversationSummaryDto
     """


    return (await asyncio_detailed(
        client=client,
cursor=cursor,
limit=limit,
channel_type=channel_type,
channel_types=channel_types,
status=status,
statuses=statuses,
assigned_to=assigned_to,
search=search,
tag_ids=tag_ids,
crm_contact_id=crm_contact_id,
channel_account_id=channel_account_id,
channel_account_ids=channel_account_ids,
unread_only=unread_only,
ads_only=ads_only,
comment_filter=comment_filter,
kind=kind,
deal_status=deal_status,
sales_stage=sales_stage,
created_from=created_from,
created_to=created_to,
ad_id=ad_id,
f=f,
with_total=with_total,
phone=phone,

    )).parsed
