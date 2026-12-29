from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.conversation_ad_context_dto import ConversationAdContextDto
  from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto





T = TypeVar("T", bound="ConversationSummaryDto")



@_attrs_define
class ConversationSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_avatar_url: None | str | Unset = UNSET
    """ Ảnh của khách """
    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    channel_account_name: None | str | Unset = UNSET
    """ Tên tài khoản kênh """
    channel_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản kênh: trang Facebook, Zalo OA, gian hàng """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    assigned_agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách """
    assigned_agent_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách """
    last_message_preview: None | str | Unset = UNSET
    """ Trích tin gần nhất """
    last_message_at: datetime.datetime | None | Unset = UNSET
    """ Tin nhắn gần nhất lúc """
    unread_count: int | Unset = UNSET
    """ Số tin chưa đọc """
    is_bot_handling: bool | Unset = UNSET
    """ Bot đang trả lời """
    is_pinned: bool | Unset = UNSET
    """ Đã ghim """
    is_muted: bool | Unset = UNSET
    """ Đã tắt thông báo """
    muted_until: datetime.datetime | None | Unset = UNSET
    """ Tắt thông báo đến """
    last_message_direction: None | str | Unset = UNSET
    """ Chiều của tin gần nhất """
    last_message_sender_name: None | str | Unset = UNSET
    """ Người gửi tin gần nhất """
    kind: None | str | Unset = UNSET
    """ Loại """
    tags: list[ConversationTagSummaryDto] | None | Unset = UNSET
    """ Các nhãn """
    channel_status: None | str | Unset = UNSET
    """ Trạng thái kênh """
    channel_warning: bool | Unset = UNSET
    """ Kênh đang có cảnh báo """
    priority: None | str | Unset = UNSET
    """ Mức ưu tiên """
    sales_stage: None | str | Unset = UNSET
    """ Bước bán hàng của hội thoại """
    ad_context: ConversationAdContextDto | Unset = UNSET
    post_id: None | str | Unset = UNSET
    """ Id bài viết """
    post_title: None | str | Unset = UNSET
    """ Tiêu đề bài viết """
    is_post_thread: bool | Unset = UNSET
    """ Là chuỗi bình luận của một bài """
    unhandled_cluster_count: int | None | Unset = UNSET
    """ Số cụm bình luận chưa xử lý """
    extracted_phone: None | str | Unset = UNSET
    """ Số điện thoại tìm thấy trong tin nhắn """
    comment_intent: None | str | Unset = UNSET
    """ Ý định trong bình luận """
    comment_handling_status: None | str | Unset = UNSET
    """ Trạng thái xử lý bình luận """
    deal_status: None | str | Unset = UNSET
    """ Kết quả chốt đơn: `None` chưa đánh dấu, `Won` đã chốt, `Lost` không chốt """
    deal_value: float | None | Unset = UNSET
    """ Giá trị đơn đã chốt, VND """
    deal_closed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm chốt đơn """
    linked_order_id: None | Unset | UUID = UNSET
    """ Id đơn đã gắn """
    linked_order_code: None | str | Unset = UNSET
    """ Mã đơn đã gắn """
    awaiting_reply_since: datetime.datetime | None | Unset = UNSET
    """ Khách chờ trả lời từ """
    snoozed_until: datetime.datetime | None | Unset = UNSET
    """ Tạm ẩn đến """
    no_reply_needed: bool | Unset = UNSET
    """ Không cần trả lời """
    ai_sentiment: None | str | Unset = UNSET
    """ Cảm xúc của khách do AI nhận ra """
    ai_intent: None | str | Unset = UNSET
    """ Ý định của khách do AI nhận ra """
    is_group: bool | Unset = UNSET
    """ Là nhóm chat """
    member_count: int | Unset = UNSET
    """ Số thành viên """
    member_avatars: list[str] | None | Unset = UNSET
    """ Ảnh các thành viên nhóm """
    lead_score: int | None | Unset = UNSET
    """ Điểm tiềm năng """
    alias: None | str | Unset = UNSET
    """ Tên gợi nhớ """
    sla_due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn phản hồi """
    sla_applicable: bool | Unset = UNSET
    """ Có áp hạn phản hồi """
    sla_excluded: bool | Unset = UNSET
    """ Không tính hạn phản hồi """
    sla_exclusion_reason: None | str | Unset = UNSET
    """ Lý do không tính hạn """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    linked_crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách CRM đã gắn """
    channel_contact_id: None | Unset | UUID = UNSET
    """ Id khách trên kênh """
    landing_url: None | str | Unset = UNSET
    """ Trang khách vào đầu tiên """
    ai_chip: None | str | Unset = UNSET
    """ Nhãn AI hiện trên hội thoại """
    last_message_by_bot: bool | Unset = UNSET
    """ Tin gần nhất do bot gửi """
    last_bot_reply_at: datetime.datetime | None | Unset = UNSET
    """ Bot trả lời lần cuối lúc """
    bot_keeps_chat: bool | Unset = UNSET
    """ Bot vẫn giữ hội thoại """
    bot_help_needed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bot cần người hỗ trợ """
    bot_help_reason: None | str | Unset = UNSET
    """ Lý do bot cần người hỗ trợ """
    follow_up_ended_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm dừng nhắc lại """
    zalo_consent_status: None | str | Unset = UNSET
    """ Trạng thái khách cho phép gọi Zalo """
    zalo_consent_until: datetime.datetime | None | Unset = UNSET
    """ Khách cho phép gọi Zalo đến """
    zalo_consent_expires_at: datetime.datetime | None | Unset = UNSET
    """ Lời xin phép gọi Zalo hết hạn lúc """
    zalo_phone_only: bool | Unset = UNSET
    """ Khách Zalo chỉ biết số điện thoại """
    crm_contact_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh của khách trong CRM """





    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_ad_context_dto import ConversationAdContextDto # noqa: PLC0415
        from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_avatar_url: None | str | Unset
        if isinstance(self.contact_avatar_url, Unset):
            contact_avatar_url = UNSET
        else:
            contact_avatar_url = self.contact_avatar_url

        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        channel_account_name: None | str | Unset
        if isinstance(self.channel_account_name, Unset):
            channel_account_name = UNSET
        else:
            channel_account_name = self.channel_account_name

        channel_account_id: None | str | Unset
        if isinstance(self.channel_account_id, Unset):
            channel_account_id = UNSET
        elif isinstance(self.channel_account_id, UUID):
            channel_account_id = str(self.channel_account_id)
        else:
            channel_account_id = self.channel_account_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        assigned_agent_id: None | str | Unset
        if isinstance(self.assigned_agent_id, Unset):
            assigned_agent_id = UNSET
        elif isinstance(self.assigned_agent_id, UUID):
            assigned_agent_id = str(self.assigned_agent_id)
        else:
            assigned_agent_id = self.assigned_agent_id

        assigned_agent_name: None | str | Unset
        if isinstance(self.assigned_agent_name, Unset):
            assigned_agent_name = UNSET
        else:
            assigned_agent_name = self.assigned_agent_name

        last_message_preview: None | str | Unset
        if isinstance(self.last_message_preview, Unset):
            last_message_preview = UNSET
        else:
            last_message_preview = self.last_message_preview

        last_message_at: None | str | Unset
        if isinstance(self.last_message_at, Unset):
            last_message_at = UNSET
        elif isinstance(self.last_message_at, datetime.datetime):
            last_message_at = self.last_message_at.isoformat()
        else:
            last_message_at = self.last_message_at

        unread_count = self.unread_count

        is_bot_handling = self.is_bot_handling

        is_pinned = self.is_pinned

        is_muted = self.is_muted

        muted_until: None | str | Unset
        if isinstance(self.muted_until, Unset):
            muted_until = UNSET
        elif isinstance(self.muted_until, datetime.datetime):
            muted_until = self.muted_until.isoformat()
        else:
            muted_until = self.muted_until

        last_message_direction: None | str | Unset
        if isinstance(self.last_message_direction, Unset):
            last_message_direction = UNSET
        else:
            last_message_direction = self.last_message_direction

        last_message_sender_name: None | str | Unset
        if isinstance(self.last_message_sender_name, Unset):
            last_message_sender_name = UNSET
        else:
            last_message_sender_name = self.last_message_sender_name

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_0_item_data in self.tags:
                tags_type_0_item = tags_type_0_item_data.to_dict()
                tags.append(tags_type_0_item)


        else:
            tags = self.tags

        channel_status: None | str | Unset
        if isinstance(self.channel_status, Unset):
            channel_status = UNSET
        else:
            channel_status = self.channel_status

        channel_warning = self.channel_warning

        priority: None | str | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        sales_stage: None | str | Unset
        if isinstance(self.sales_stage, Unset):
            sales_stage = UNSET
        else:
            sales_stage = self.sales_stage

        ad_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ad_context, Unset):
            ad_context = self.ad_context.to_dict()

        post_id: None | str | Unset
        if isinstance(self.post_id, Unset):
            post_id = UNSET
        else:
            post_id = self.post_id

        post_title: None | str | Unset
        if isinstance(self.post_title, Unset):
            post_title = UNSET
        else:
            post_title = self.post_title

        is_post_thread = self.is_post_thread

        unhandled_cluster_count: int | None | Unset
        if isinstance(self.unhandled_cluster_count, Unset):
            unhandled_cluster_count = UNSET
        else:
            unhandled_cluster_count = self.unhandled_cluster_count

        extracted_phone: None | str | Unset
        if isinstance(self.extracted_phone, Unset):
            extracted_phone = UNSET
        else:
            extracted_phone = self.extracted_phone

        comment_intent: None | str | Unset
        if isinstance(self.comment_intent, Unset):
            comment_intent = UNSET
        else:
            comment_intent = self.comment_intent

        comment_handling_status: None | str | Unset
        if isinstance(self.comment_handling_status, Unset):
            comment_handling_status = UNSET
        else:
            comment_handling_status = self.comment_handling_status

        deal_status: None | str | Unset
        if isinstance(self.deal_status, Unset):
            deal_status = UNSET
        else:
            deal_status = self.deal_status

        deal_value: float | None | Unset
        if isinstance(self.deal_value, Unset):
            deal_value = UNSET
        else:
            deal_value = self.deal_value

        deal_closed_at: None | str | Unset
        if isinstance(self.deal_closed_at, Unset):
            deal_closed_at = UNSET
        elif isinstance(self.deal_closed_at, datetime.datetime):
            deal_closed_at = self.deal_closed_at.isoformat()
        else:
            deal_closed_at = self.deal_closed_at

        linked_order_id: None | str | Unset
        if isinstance(self.linked_order_id, Unset):
            linked_order_id = UNSET
        elif isinstance(self.linked_order_id, UUID):
            linked_order_id = str(self.linked_order_id)
        else:
            linked_order_id = self.linked_order_id

        linked_order_code: None | str | Unset
        if isinstance(self.linked_order_code, Unset):
            linked_order_code = UNSET
        else:
            linked_order_code = self.linked_order_code

        awaiting_reply_since: None | str | Unset
        if isinstance(self.awaiting_reply_since, Unset):
            awaiting_reply_since = UNSET
        elif isinstance(self.awaiting_reply_since, datetime.datetime):
            awaiting_reply_since = self.awaiting_reply_since.isoformat()
        else:
            awaiting_reply_since = self.awaiting_reply_since

        snoozed_until: None | str | Unset
        if isinstance(self.snoozed_until, Unset):
            snoozed_until = UNSET
        elif isinstance(self.snoozed_until, datetime.datetime):
            snoozed_until = self.snoozed_until.isoformat()
        else:
            snoozed_until = self.snoozed_until

        no_reply_needed = self.no_reply_needed

        ai_sentiment: None | str | Unset
        if isinstance(self.ai_sentiment, Unset):
            ai_sentiment = UNSET
        else:
            ai_sentiment = self.ai_sentiment

        ai_intent: None | str | Unset
        if isinstance(self.ai_intent, Unset):
            ai_intent = UNSET
        else:
            ai_intent = self.ai_intent

        is_group = self.is_group

        member_count = self.member_count

        member_avatars: list[str] | None | Unset
        if isinstance(self.member_avatars, Unset):
            member_avatars = UNSET
        elif isinstance(self.member_avatars, list):
            member_avatars = self.member_avatars


        else:
            member_avatars = self.member_avatars

        lead_score: int | None | Unset
        if isinstance(self.lead_score, Unset):
            lead_score = UNSET
        else:
            lead_score = self.lead_score

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        sla_due_at: None | str | Unset
        if isinstance(self.sla_due_at, Unset):
            sla_due_at = UNSET
        elif isinstance(self.sla_due_at, datetime.datetime):
            sla_due_at = self.sla_due_at.isoformat()
        else:
            sla_due_at = self.sla_due_at

        sla_applicable = self.sla_applicable

        sla_excluded = self.sla_excluded

        sla_exclusion_reason: None | str | Unset
        if isinstance(self.sla_exclusion_reason, Unset):
            sla_exclusion_reason = UNSET
        else:
            sla_exclusion_reason = self.sla_exclusion_reason

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        linked_crm_contact_id: None | str | Unset
        if isinstance(self.linked_crm_contact_id, Unset):
            linked_crm_contact_id = UNSET
        elif isinstance(self.linked_crm_contact_id, UUID):
            linked_crm_contact_id = str(self.linked_crm_contact_id)
        else:
            linked_crm_contact_id = self.linked_crm_contact_id

        channel_contact_id: None | str | Unset
        if isinstance(self.channel_contact_id, Unset):
            channel_contact_id = UNSET
        elif isinstance(self.channel_contact_id, UUID):
            channel_contact_id = str(self.channel_contact_id)
        else:
            channel_contact_id = self.channel_contact_id

        landing_url: None | str | Unset
        if isinstance(self.landing_url, Unset):
            landing_url = UNSET
        else:
            landing_url = self.landing_url

        ai_chip: None | str | Unset
        if isinstance(self.ai_chip, Unset):
            ai_chip = UNSET
        else:
            ai_chip = self.ai_chip

        last_message_by_bot = self.last_message_by_bot

        last_bot_reply_at: None | str | Unset
        if isinstance(self.last_bot_reply_at, Unset):
            last_bot_reply_at = UNSET
        elif isinstance(self.last_bot_reply_at, datetime.datetime):
            last_bot_reply_at = self.last_bot_reply_at.isoformat()
        else:
            last_bot_reply_at = self.last_bot_reply_at

        bot_keeps_chat = self.bot_keeps_chat

        bot_help_needed_at: None | str | Unset
        if isinstance(self.bot_help_needed_at, Unset):
            bot_help_needed_at = UNSET
        elif isinstance(self.bot_help_needed_at, datetime.datetime):
            bot_help_needed_at = self.bot_help_needed_at.isoformat()
        else:
            bot_help_needed_at = self.bot_help_needed_at

        bot_help_reason: None | str | Unset
        if isinstance(self.bot_help_reason, Unset):
            bot_help_reason = UNSET
        else:
            bot_help_reason = self.bot_help_reason

        follow_up_ended_at: None | str | Unset
        if isinstance(self.follow_up_ended_at, Unset):
            follow_up_ended_at = UNSET
        elif isinstance(self.follow_up_ended_at, datetime.datetime):
            follow_up_ended_at = self.follow_up_ended_at.isoformat()
        else:
            follow_up_ended_at = self.follow_up_ended_at

        zalo_consent_status: None | str | Unset
        if isinstance(self.zalo_consent_status, Unset):
            zalo_consent_status = UNSET
        else:
            zalo_consent_status = self.zalo_consent_status

        zalo_consent_until: None | str | Unset
        if isinstance(self.zalo_consent_until, Unset):
            zalo_consent_until = UNSET
        elif isinstance(self.zalo_consent_until, datetime.datetime):
            zalo_consent_until = self.zalo_consent_until.isoformat()
        else:
            zalo_consent_until = self.zalo_consent_until

        zalo_consent_expires_at: None | str | Unset
        if isinstance(self.zalo_consent_expires_at, Unset):
            zalo_consent_expires_at = UNSET
        elif isinstance(self.zalo_consent_expires_at, datetime.datetime):
            zalo_consent_expires_at = self.zalo_consent_expires_at.isoformat()
        else:
            zalo_consent_expires_at = self.zalo_consent_expires_at

        zalo_phone_only = self.zalo_phone_only

        crm_contact_branch_id: None | str | Unset
        if isinstance(self.crm_contact_branch_id, Unset):
            crm_contact_branch_id = UNSET
        elif isinstance(self.crm_contact_branch_id, UUID):
            crm_contact_branch_id = str(self.crm_contact_branch_id)
        else:
            crm_contact_branch_id = self.crm_contact_branch_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_avatar_url is not UNSET:
            field_dict["contactAvatarUrl"] = contact_avatar_url
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if channel_account_name is not UNSET:
            field_dict["channelAccountName"] = channel_account_name
        if channel_account_id is not UNSET:
            field_dict["channelAccountId"] = channel_account_id
        if status is not UNSET:
            field_dict["status"] = status
        if assigned_agent_id is not UNSET:
            field_dict["assignedAgentId"] = assigned_agent_id
        if assigned_agent_name is not UNSET:
            field_dict["assignedAgentName"] = assigned_agent_name
        if last_message_preview is not UNSET:
            field_dict["lastMessagePreview"] = last_message_preview
        if last_message_at is not UNSET:
            field_dict["lastMessageAt"] = last_message_at
        if unread_count is not UNSET:
            field_dict["unreadCount"] = unread_count
        if is_bot_handling is not UNSET:
            field_dict["isBotHandling"] = is_bot_handling
        if is_pinned is not UNSET:
            field_dict["isPinned"] = is_pinned
        if is_muted is not UNSET:
            field_dict["isMuted"] = is_muted
        if muted_until is not UNSET:
            field_dict["mutedUntil"] = muted_until
        if last_message_direction is not UNSET:
            field_dict["lastMessageDirection"] = last_message_direction
        if last_message_sender_name is not UNSET:
            field_dict["lastMessageSenderName"] = last_message_sender_name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if tags is not UNSET:
            field_dict["tags"] = tags
        if channel_status is not UNSET:
            field_dict["channelStatus"] = channel_status
        if channel_warning is not UNSET:
            field_dict["channelWarning"] = channel_warning
        if priority is not UNSET:
            field_dict["priority"] = priority
        if sales_stage is not UNSET:
            field_dict["salesStage"] = sales_stage
        if ad_context is not UNSET:
            field_dict["adContext"] = ad_context
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if post_title is not UNSET:
            field_dict["postTitle"] = post_title
        if is_post_thread is not UNSET:
            field_dict["isPostThread"] = is_post_thread
        if unhandled_cluster_count is not UNSET:
            field_dict["unhandledClusterCount"] = unhandled_cluster_count
        if extracted_phone is not UNSET:
            field_dict["extractedPhone"] = extracted_phone
        if comment_intent is not UNSET:
            field_dict["commentIntent"] = comment_intent
        if comment_handling_status is not UNSET:
            field_dict["commentHandlingStatus"] = comment_handling_status
        if deal_status is not UNSET:
            field_dict["dealStatus"] = deal_status
        if deal_value is not UNSET:
            field_dict["dealValue"] = deal_value
        if deal_closed_at is not UNSET:
            field_dict["dealClosedAt"] = deal_closed_at
        if linked_order_id is not UNSET:
            field_dict["linkedOrderId"] = linked_order_id
        if linked_order_code is not UNSET:
            field_dict["linkedOrderCode"] = linked_order_code
        if awaiting_reply_since is not UNSET:
            field_dict["awaitingReplySince"] = awaiting_reply_since
        if snoozed_until is not UNSET:
            field_dict["snoozedUntil"] = snoozed_until
        if no_reply_needed is not UNSET:
            field_dict["noReplyNeeded"] = no_reply_needed
        if ai_sentiment is not UNSET:
            field_dict["aiSentiment"] = ai_sentiment
        if ai_intent is not UNSET:
            field_dict["aiIntent"] = ai_intent
        if is_group is not UNSET:
            field_dict["isGroup"] = is_group
        if member_count is not UNSET:
            field_dict["memberCount"] = member_count
        if member_avatars is not UNSET:
            field_dict["memberAvatars"] = member_avatars
        if lead_score is not UNSET:
            field_dict["leadScore"] = lead_score
        if alias is not UNSET:
            field_dict["alias"] = alias
        if sla_due_at is not UNSET:
            field_dict["slaDueAt"] = sla_due_at
        if sla_applicable is not UNSET:
            field_dict["slaApplicable"] = sla_applicable
        if sla_excluded is not UNSET:
            field_dict["slaExcluded"] = sla_excluded
        if sla_exclusion_reason is not UNSET:
            field_dict["slaExclusionReason"] = sla_exclusion_reason
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if linked_crm_contact_id is not UNSET:
            field_dict["linkedCrmContactId"] = linked_crm_contact_id
        if channel_contact_id is not UNSET:
            field_dict["channelContactId"] = channel_contact_id
        if landing_url is not UNSET:
            field_dict["landingUrl"] = landing_url
        if ai_chip is not UNSET:
            field_dict["aiChip"] = ai_chip
        if last_message_by_bot is not UNSET:
            field_dict["lastMessageByBot"] = last_message_by_bot
        if last_bot_reply_at is not UNSET:
            field_dict["lastBotReplyAt"] = last_bot_reply_at
        if bot_keeps_chat is not UNSET:
            field_dict["botKeepsChat"] = bot_keeps_chat
        if bot_help_needed_at is not UNSET:
            field_dict["botHelpNeededAt"] = bot_help_needed_at
        if bot_help_reason is not UNSET:
            field_dict["botHelpReason"] = bot_help_reason
        if follow_up_ended_at is not UNSET:
            field_dict["followUpEndedAt"] = follow_up_ended_at
        if zalo_consent_status is not UNSET:
            field_dict["zaloConsentStatus"] = zalo_consent_status
        if zalo_consent_until is not UNSET:
            field_dict["zaloConsentUntil"] = zalo_consent_until
        if zalo_consent_expires_at is not UNSET:
            field_dict["zaloConsentExpiresAt"] = zalo_consent_expires_at
        if zalo_phone_only is not UNSET:
            field_dict["zaloPhoneOnly"] = zalo_phone_only
        if crm_contact_branch_id is not UNSET:
            field_dict["crmContactBranchId"] = crm_contact_branch_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_ad_context_dto import ConversationAdContextDto # noqa: PLC0415
        from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_contact_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_avatar_url = _parse_contact_avatar_url(d.pop("contactAvatarUrl", UNSET))


        def _parse_channel_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))


        def _parse_channel_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_account_name = _parse_channel_account_name(d.pop("channelAccountName", UNSET))


        def _parse_channel_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_account_id_type_0 = UUID(data)



                return channel_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        channel_account_id = _parse_channel_account_id(d.pop("channelAccountId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_assigned_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_agent_id_type_0 = UUID(data)



                return assigned_agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_agent_id = _parse_assigned_agent_id(d.pop("assignedAgentId", UNSET))


        def _parse_assigned_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_agent_name = _parse_assigned_agent_name(d.pop("assignedAgentName", UNSET))


        def _parse_last_message_preview(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_message_preview = _parse_last_message_preview(d.pop("lastMessagePreview", UNSET))


        def _parse_last_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_message_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_message_at = _parse_last_message_at(d.pop("lastMessageAt", UNSET))


        unread_count = d.pop("unreadCount", UNSET)

        is_bot_handling = d.pop("isBotHandling", UNSET)

        is_pinned = d.pop("isPinned", UNSET)

        is_muted = d.pop("isMuted", UNSET)

        def _parse_muted_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                muted_until_type_0 = datetime.datetime.fromisoformat(data)



                return muted_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        muted_until = _parse_muted_until(d.pop("mutedUntil", UNSET))


        def _parse_last_message_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_message_direction = _parse_last_message_direction(d.pop("lastMessageDirection", UNSET))


        def _parse_last_message_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_message_sender_name = _parse_last_message_sender_name(d.pop("lastMessageSenderName", UNSET))


        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_tags(data: object) -> list[ConversationTagSummaryDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = []
                _tags_type_0 = data
                for tags_type_0_item_data in (_tags_type_0):
                    tags_type_0_item = ConversationTagSummaryDto.from_dict(tags_type_0_item_data)



                    tags_type_0.append(tags_type_0_item)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ConversationTagSummaryDto] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        def _parse_channel_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_status = _parse_channel_status(d.pop("channelStatus", UNSET))


        channel_warning = d.pop("channelWarning", UNSET)

        def _parse_priority(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))


        def _parse_sales_stage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_stage = _parse_sales_stage(d.pop("salesStage", UNSET))


        _ad_context = d.pop("adContext", UNSET)
        ad_context: ConversationAdContextDto | Unset
        if isinstance(_ad_context,  Unset):
            ad_context = UNSET
        else:
            ad_context = ConversationAdContextDto.from_dict(_ad_context)




        def _parse_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_id = _parse_post_id(d.pop("postId", UNSET))


        def _parse_post_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_title = _parse_post_title(d.pop("postTitle", UNSET))


        is_post_thread = d.pop("isPostThread", UNSET)

        def _parse_unhandled_cluster_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unhandled_cluster_count = _parse_unhandled_cluster_count(d.pop("unhandledClusterCount", UNSET))


        def _parse_extracted_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extracted_phone = _parse_extracted_phone(d.pop("extractedPhone", UNSET))


        def _parse_comment_intent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment_intent = _parse_comment_intent(d.pop("commentIntent", UNSET))


        def _parse_comment_handling_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment_handling_status = _parse_comment_handling_status(d.pop("commentHandlingStatus", UNSET))


        def _parse_deal_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deal_status = _parse_deal_status(d.pop("dealStatus", UNSET))


        def _parse_deal_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        deal_value = _parse_deal_value(d.pop("dealValue", UNSET))


        def _parse_deal_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deal_closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return deal_closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deal_closed_at = _parse_deal_closed_at(d.pop("dealClosedAt", UNSET))


        def _parse_linked_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_order_id_type_0 = UUID(data)



                return linked_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_order_id = _parse_linked_order_id(d.pop("linkedOrderId", UNSET))


        def _parse_linked_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_order_code = _parse_linked_order_code(d.pop("linkedOrderCode", UNSET))


        def _parse_awaiting_reply_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                awaiting_reply_since_type_0 = datetime.datetime.fromisoformat(data)



                return awaiting_reply_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        awaiting_reply_since = _parse_awaiting_reply_since(d.pop("awaitingReplySince", UNSET))


        def _parse_snoozed_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                snoozed_until_type_0 = datetime.datetime.fromisoformat(data)



                return snoozed_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        snoozed_until = _parse_snoozed_until(d.pop("snoozedUntil", UNSET))


        no_reply_needed = d.pop("noReplyNeeded", UNSET)

        def _parse_ai_sentiment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ai_sentiment = _parse_ai_sentiment(d.pop("aiSentiment", UNSET))


        def _parse_ai_intent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ai_intent = _parse_ai_intent(d.pop("aiIntent", UNSET))


        is_group = d.pop("isGroup", UNSET)

        member_count = d.pop("memberCount", UNSET)

        def _parse_member_avatars(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                member_avatars_type_0 = cast(list[str], data)

                return member_avatars_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        member_avatars = _parse_member_avatars(d.pop("memberAvatars", UNSET))


        def _parse_lead_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lead_score = _parse_lead_score(d.pop("leadScore", UNSET))


        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))


        def _parse_sla_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sla_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return sla_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sla_due_at = _parse_sla_due_at(d.pop("slaDueAt", UNSET))


        sla_applicable = d.pop("slaApplicable", UNSET)

        sla_excluded = d.pop("slaExcluded", UNSET)

        def _parse_sla_exclusion_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_exclusion_reason = _parse_sla_exclusion_reason(d.pop("slaExclusionReason", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_linked_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_crm_contact_id_type_0 = UUID(data)



                return linked_crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_crm_contact_id = _parse_linked_crm_contact_id(d.pop("linkedCrmContactId", UNSET))


        def _parse_channel_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_contact_id_type_0 = UUID(data)



                return channel_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        channel_contact_id = _parse_channel_contact_id(d.pop("channelContactId", UNSET))


        def _parse_landing_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        landing_url = _parse_landing_url(d.pop("landingUrl", UNSET))


        def _parse_ai_chip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ai_chip = _parse_ai_chip(d.pop("aiChip", UNSET))


        last_message_by_bot = d.pop("lastMessageByBot", UNSET)

        def _parse_last_bot_reply_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_bot_reply_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_bot_reply_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_bot_reply_at = _parse_last_bot_reply_at(d.pop("lastBotReplyAt", UNSET))


        bot_keeps_chat = d.pop("botKeepsChat", UNSET)

        def _parse_bot_help_needed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bot_help_needed_at_type_0 = datetime.datetime.fromisoformat(data)



                return bot_help_needed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        bot_help_needed_at = _parse_bot_help_needed_at(d.pop("botHelpNeededAt", UNSET))


        def _parse_bot_help_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bot_help_reason = _parse_bot_help_reason(d.pop("botHelpReason", UNSET))


        def _parse_follow_up_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                follow_up_ended_at_type_0 = datetime.datetime.fromisoformat(data)



                return follow_up_ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        follow_up_ended_at = _parse_follow_up_ended_at(d.pop("followUpEndedAt", UNSET))


        def _parse_zalo_consent_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_consent_status = _parse_zalo_consent_status(d.pop("zaloConsentStatus", UNSET))


        def _parse_zalo_consent_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zalo_consent_until_type_0 = datetime.datetime.fromisoformat(data)



                return zalo_consent_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        zalo_consent_until = _parse_zalo_consent_until(d.pop("zaloConsentUntil", UNSET))


        def _parse_zalo_consent_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zalo_consent_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return zalo_consent_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        zalo_consent_expires_at = _parse_zalo_consent_expires_at(d.pop("zaloConsentExpiresAt", UNSET))


        zalo_phone_only = d.pop("zaloPhoneOnly", UNSET)

        def _parse_crm_contact_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_branch_id_type_0 = UUID(data)



                return crm_contact_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_branch_id = _parse_crm_contact_branch_id(d.pop("crmContactBranchId", UNSET))


        conversation_summary_dto = cls(
            id=id,
            contact_name=contact_name,
            contact_avatar_url=contact_avatar_url,
            channel_type=channel_type,
            channel_account_name=channel_account_name,
            channel_account_id=channel_account_id,
            status=status,
            assigned_agent_id=assigned_agent_id,
            assigned_agent_name=assigned_agent_name,
            last_message_preview=last_message_preview,
            last_message_at=last_message_at,
            unread_count=unread_count,
            is_bot_handling=is_bot_handling,
            is_pinned=is_pinned,
            is_muted=is_muted,
            muted_until=muted_until,
            last_message_direction=last_message_direction,
            last_message_sender_name=last_message_sender_name,
            kind=kind,
            tags=tags,
            channel_status=channel_status,
            channel_warning=channel_warning,
            priority=priority,
            sales_stage=sales_stage,
            ad_context=ad_context,
            post_id=post_id,
            post_title=post_title,
            is_post_thread=is_post_thread,
            unhandled_cluster_count=unhandled_cluster_count,
            extracted_phone=extracted_phone,
            comment_intent=comment_intent,
            comment_handling_status=comment_handling_status,
            deal_status=deal_status,
            deal_value=deal_value,
            deal_closed_at=deal_closed_at,
            linked_order_id=linked_order_id,
            linked_order_code=linked_order_code,
            awaiting_reply_since=awaiting_reply_since,
            snoozed_until=snoozed_until,
            no_reply_needed=no_reply_needed,
            ai_sentiment=ai_sentiment,
            ai_intent=ai_intent,
            is_group=is_group,
            member_count=member_count,
            member_avatars=member_avatars,
            lead_score=lead_score,
            alias=alias,
            sla_due_at=sla_due_at,
            sla_applicable=sla_applicable,
            sla_excluded=sla_excluded,
            sla_exclusion_reason=sla_exclusion_reason,
            contact_phone=contact_phone,
            linked_crm_contact_id=linked_crm_contact_id,
            channel_contact_id=channel_contact_id,
            landing_url=landing_url,
            ai_chip=ai_chip,
            last_message_by_bot=last_message_by_bot,
            last_bot_reply_at=last_bot_reply_at,
            bot_keeps_chat=bot_keeps_chat,
            bot_help_needed_at=bot_help_needed_at,
            bot_help_reason=bot_help_reason,
            follow_up_ended_at=follow_up_ended_at,
            zalo_consent_status=zalo_consent_status,
            zalo_consent_until=zalo_consent_until,
            zalo_consent_expires_at=zalo_consent_expires_at,
            zalo_phone_only=zalo_phone_only,
            crm_contact_branch_id=crm_contact_branch_id,
        )

        return conversation_summary_dto

