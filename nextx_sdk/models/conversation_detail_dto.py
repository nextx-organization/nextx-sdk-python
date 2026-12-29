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
  from ..models.conversation_attribution_dto import ConversationAttributionDto
  from ..models.conversation_detail_dto_contact_metadata_type_0 import ConversationDetailDtoContactMetadataType0
  from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto
  from ..models.facebook_post_context_dto import FacebookPostContextDto
  from ..models.message_dto import MessageDto
  from ..models.private_reply_context_dto import PrivateReplyContextDto
  from ..models.threads_post_context_dto import ThreadsPostContextDto





T = TypeVar("T", bound="ConversationDetailDto")



@_attrs_define
class ConversationDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    channel_account_name: None | str | Unset = UNSET
    """ Tên tài khoản kênh """
    channel_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản kênh: trang Facebook, Zalo OA, gian hàng """
    channel_contact_id: UUID | Unset = UNSET
    """ Id khách trên kênh """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_avatar_url: None | str | Unset = UNSET
    """ Ảnh của khách """
    contact_channel_user_id: None | str | Unset = UNSET
    """ Id khách trên kênh chat """
    contact_email: None | str | Unset = UNSET
    """ Email của khách """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    contact_metadata: ConversationDetailDtoContactMetadataType0 | None | Unset = UNSET
    """ Dữ liệu kèm theo của khách """
    linked_crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách CRM đã gắn """
    linked_crm_contact_name: None | str | Unset = UNSET
    """ Tên khách CRM đã gắn """
    crm_contact_tier: None | str | Unset = UNSET
    """ Hạng khách trong CRM """
    crm_open_ticket_count: int | None | Unset = UNSET
    """ Số phiếu hỗ trợ đang mở """
    linked_crm_ticket_id: None | Unset | UUID = UNSET
    """ Id phiếu hỗ trợ đã gắn """
    assigned_agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên phụ trách """
    assigned_agent_name: None | str | Unset = UNSET
    """ Tên nhân viên phụ trách """
    assigned_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm giao """
    unread_count: int | Unset = UNSET
    """ Số tin chưa đọc """
    bot_attempt_count: int | Unset = UNSET
    """ Số lần bot đã thử trả lời """
    escalation_reason: None | str | Unset = UNSET
    """ Lý do chuyển cấp """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    resolved_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """
    recent_messages: list[MessageDto] | None | Unset = UNSET
    """ Các tin gần nhất """
    is_pinned: bool | Unset = UNSET
    """ Đã ghim """
    is_muted: bool | Unset = UNSET
    """ Đã tắt thông báo """
    muted_until: datetime.datetime | None | Unset = UNSET
    """ Tắt thông báo đến """
    channel_status: None | str | Unset = UNSET
    """ Trạng thái kênh """
    can_send_message: bool | Unset = UNSET
    """ Gửi tin được """
    channel_error_reason: None | str | Unset = UNSET
    """ Lý do kênh lỗi """
    channel_warning: bool | Unset = UNSET
    """ Kênh đang có cảnh báo """
    channel_token_expires_at: datetime.datetime | None | Unset = UNSET
    """ Kết nối kênh hết hạn lúc """
    attribution: ConversationAttributionDto | Unset = UNSET
    linked_crm_lead_id: None | Unset | UUID = UNSET
    """ Id lead CRM đã gắn """
    linked_crm_contact_tags: list[str] | None | Unset = UNSET
    """ Nhãn của khách CRM đã gắn """
    crm_lifetime_value: float | None | Unset = UNSET
    """ Tổng giá trị khách đã mua, VND """
    crm_lifecycle_stage: None | str | Unset = UNSET
    """ Chặng của khách trong CRM """
    crm_is_customer: bool | Unset = UNSET
    """ Đã là khách hàng trong CRM """
    contact_job_title: None | str | Unset = UNSET
    """ Chức danh của khách """
    contact_company_name: None | str | Unset = UNSET
    """ Công ty của khách """
    priority: None | str | Unset = UNSET
    """ Mức ưu tiên """
    sales_stage: None | str | Unset = UNSET
    """ Bước bán hàng của hội thoại """
    last_read_by_agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên đọc lần cuối """
    last_read_by_agent_name: None | str | Unset = UNSET
    """ Tên nhân viên đọc lần cuối """
    last_read_by_agent_at: datetime.datetime | None | Unset = UNSET
    """ Nhân viên đọc lần cuối lúc """
    tags: list[ConversationTagSummaryDto] | None | Unset = UNSET
    """ Các nhãn """
    conversation_kind: None | str | Unset = UNSET
    """ Loại hội thoại: `Message` tin nhắn, `Comment` bình luận """
    is_post_thread: bool | Unset = UNSET
    """ Là chuỗi bình luận của một bài """
    facebook_post: FacebookPostContextDto | Unset = UNSET
    threads_post: ThreadsPostContextDto | Unset = UNSET
    can_delete_threads_post: bool | None | Unset = UNSET
    """ Xoá được bài Threads """
    ad_context: ConversationAdContextDto | Unset = UNSET
    extracted_phone: None | str | Unset = UNSET
    """ Số điện thoại tìm thấy trong tin nhắn """
    comment_intent: None | str | Unset = UNSET
    """ Ý định trong bình luận """
    comment_handling_status: None | str | Unset = UNSET
    """ Trạng thái xử lý bình luận """
    private_reply_context: PrivateReplyContextDto | Unset = UNSET
    suggested_reply: None | str | Unset = UNSET
    """ Câu trả lời gợi ý """
    suggested_reply_similarity: float | None | Unset = UNSET
    """ Độ giống của gợi ý """
    suggested_reply_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gợi ý """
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
    is_internal: bool | Unset = UNSET
    """ Nội bộ, khách không thấy """
    member_avatars: list[str] | None | Unset = UNSET
    """ Ảnh các thành viên nhóm """
    summary: None | str | Unset = UNSET
    """ Phần tổng hợp """
    summary_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm tóm tắt """
    lead_score: int | None | Unset = UNSET
    """ Điểm tiềm năng """
    lead_score_reasons: None | str | Unset = UNSET
    """ Lý do chấm điểm """
    lead_score_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm chấm điểm """
    messaging_window_mode: None | str | Unset = UNSET
    """ Tình trạng thời hạn nhắn tin của kênh """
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
    referral_code: None | str | Unset = UNSET
    """ Mã giới thiệu """
    assigned_by_referral_code: bool | Unset = UNSET
    """ Được giao nhờ mã giới thiệu """
    ai_state: None | str | Unset = UNSET
    """ Trạng thái của AI trong hội thoại """
    agent_reply_mode: None | str | Unset = UNSET
    """ Cách nhân viên trả lời """
    contact_birth_day: int | None | Unset = UNSET
    """ Ngày sinh của khách """
    contact_birth_month: int | None | Unset = UNSET
    """ Tháng sinh của khách """
    contact_birth_year: int | None | Unset = UNSET
    """ Năm sinh của khách """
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





    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_ad_context_dto import ConversationAdContextDto # noqa: PLC0415
        from ..models.conversation_attribution_dto import ConversationAttributionDto # noqa: PLC0415
        from ..models.conversation_detail_dto_contact_metadata_type_0 import ConversationDetailDtoContactMetadataType0 # noqa: PLC0415
        from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto # noqa: PLC0415
        from ..models.facebook_post_context_dto import FacebookPostContextDto # noqa: PLC0415
        from ..models.message_dto import MessageDto # noqa: PLC0415
        from ..models.private_reply_context_dto import PrivateReplyContextDto # noqa: PLC0415
        from ..models.threads_post_context_dto import ThreadsPostContextDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        channel_contact_id: str | Unset = UNSET
        if not isinstance(self.channel_contact_id, Unset):
            channel_contact_id = str(self.channel_contact_id)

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

        contact_channel_user_id: None | str | Unset
        if isinstance(self.contact_channel_user_id, Unset):
            contact_channel_user_id = UNSET
        else:
            contact_channel_user_id = self.contact_channel_user_id

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        contact_metadata: dict[str, Any] | None | Unset
        if isinstance(self.contact_metadata, Unset):
            contact_metadata = UNSET
        elif isinstance(self.contact_metadata, ConversationDetailDtoContactMetadataType0):
            contact_metadata = self.contact_metadata.to_dict()
        else:
            contact_metadata = self.contact_metadata

        linked_crm_contact_id: None | str | Unset
        if isinstance(self.linked_crm_contact_id, Unset):
            linked_crm_contact_id = UNSET
        elif isinstance(self.linked_crm_contact_id, UUID):
            linked_crm_contact_id = str(self.linked_crm_contact_id)
        else:
            linked_crm_contact_id = self.linked_crm_contact_id

        linked_crm_contact_name: None | str | Unset
        if isinstance(self.linked_crm_contact_name, Unset):
            linked_crm_contact_name = UNSET
        else:
            linked_crm_contact_name = self.linked_crm_contact_name

        crm_contact_tier: None | str | Unset
        if isinstance(self.crm_contact_tier, Unset):
            crm_contact_tier = UNSET
        else:
            crm_contact_tier = self.crm_contact_tier

        crm_open_ticket_count: int | None | Unset
        if isinstance(self.crm_open_ticket_count, Unset):
            crm_open_ticket_count = UNSET
        else:
            crm_open_ticket_count = self.crm_open_ticket_count

        linked_crm_ticket_id: None | str | Unset
        if isinstance(self.linked_crm_ticket_id, Unset):
            linked_crm_ticket_id = UNSET
        elif isinstance(self.linked_crm_ticket_id, UUID):
            linked_crm_ticket_id = str(self.linked_crm_ticket_id)
        else:
            linked_crm_ticket_id = self.linked_crm_ticket_id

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

        assigned_at: None | str | Unset
        if isinstance(self.assigned_at, Unset):
            assigned_at = UNSET
        elif isinstance(self.assigned_at, datetime.datetime):
            assigned_at = self.assigned_at.isoformat()
        else:
            assigned_at = self.assigned_at

        unread_count = self.unread_count

        bot_attempt_count = self.bot_attempt_count

        escalation_reason: None | str | Unset
        if isinstance(self.escalation_reason, Unset):
            escalation_reason = UNSET
        else:
            escalation_reason = self.escalation_reason

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        recent_messages: list[dict[str, Any]] | None | Unset
        if isinstance(self.recent_messages, Unset):
            recent_messages = UNSET
        elif isinstance(self.recent_messages, list):
            recent_messages = []
            for recent_messages_type_0_item_data in self.recent_messages:
                recent_messages_type_0_item = recent_messages_type_0_item_data.to_dict()
                recent_messages.append(recent_messages_type_0_item)


        else:
            recent_messages = self.recent_messages

        is_pinned = self.is_pinned

        is_muted = self.is_muted

        muted_until: None | str | Unset
        if isinstance(self.muted_until, Unset):
            muted_until = UNSET
        elif isinstance(self.muted_until, datetime.datetime):
            muted_until = self.muted_until.isoformat()
        else:
            muted_until = self.muted_until

        channel_status: None | str | Unset
        if isinstance(self.channel_status, Unset):
            channel_status = UNSET
        else:
            channel_status = self.channel_status

        can_send_message = self.can_send_message

        channel_error_reason: None | str | Unset
        if isinstance(self.channel_error_reason, Unset):
            channel_error_reason = UNSET
        else:
            channel_error_reason = self.channel_error_reason

        channel_warning = self.channel_warning

        channel_token_expires_at: None | str | Unset
        if isinstance(self.channel_token_expires_at, Unset):
            channel_token_expires_at = UNSET
        elif isinstance(self.channel_token_expires_at, datetime.datetime):
            channel_token_expires_at = self.channel_token_expires_at.isoformat()
        else:
            channel_token_expires_at = self.channel_token_expires_at

        attribution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribution, Unset):
            attribution = self.attribution.to_dict()

        linked_crm_lead_id: None | str | Unset
        if isinstance(self.linked_crm_lead_id, Unset):
            linked_crm_lead_id = UNSET
        elif isinstance(self.linked_crm_lead_id, UUID):
            linked_crm_lead_id = str(self.linked_crm_lead_id)
        else:
            linked_crm_lead_id = self.linked_crm_lead_id

        linked_crm_contact_tags: list[str] | None | Unset
        if isinstance(self.linked_crm_contact_tags, Unset):
            linked_crm_contact_tags = UNSET
        elif isinstance(self.linked_crm_contact_tags, list):
            linked_crm_contact_tags = self.linked_crm_contact_tags


        else:
            linked_crm_contact_tags = self.linked_crm_contact_tags

        crm_lifetime_value: float | None | Unset
        if isinstance(self.crm_lifetime_value, Unset):
            crm_lifetime_value = UNSET
        else:
            crm_lifetime_value = self.crm_lifetime_value

        crm_lifecycle_stage: None | str | Unset
        if isinstance(self.crm_lifecycle_stage, Unset):
            crm_lifecycle_stage = UNSET
        else:
            crm_lifecycle_stage = self.crm_lifecycle_stage

        crm_is_customer = self.crm_is_customer

        contact_job_title: None | str | Unset
        if isinstance(self.contact_job_title, Unset):
            contact_job_title = UNSET
        else:
            contact_job_title = self.contact_job_title

        contact_company_name: None | str | Unset
        if isinstance(self.contact_company_name, Unset):
            contact_company_name = UNSET
        else:
            contact_company_name = self.contact_company_name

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

        last_read_by_agent_id: None | str | Unset
        if isinstance(self.last_read_by_agent_id, Unset):
            last_read_by_agent_id = UNSET
        elif isinstance(self.last_read_by_agent_id, UUID):
            last_read_by_agent_id = str(self.last_read_by_agent_id)
        else:
            last_read_by_agent_id = self.last_read_by_agent_id

        last_read_by_agent_name: None | str | Unset
        if isinstance(self.last_read_by_agent_name, Unset):
            last_read_by_agent_name = UNSET
        else:
            last_read_by_agent_name = self.last_read_by_agent_name

        last_read_by_agent_at: None | str | Unset
        if isinstance(self.last_read_by_agent_at, Unset):
            last_read_by_agent_at = UNSET
        elif isinstance(self.last_read_by_agent_at, datetime.datetime):
            last_read_by_agent_at = self.last_read_by_agent_at.isoformat()
        else:
            last_read_by_agent_at = self.last_read_by_agent_at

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

        conversation_kind: None | str | Unset
        if isinstance(self.conversation_kind, Unset):
            conversation_kind = UNSET
        else:
            conversation_kind = self.conversation_kind

        is_post_thread = self.is_post_thread

        facebook_post: dict[str, Any] | Unset = UNSET
        if not isinstance(self.facebook_post, Unset):
            facebook_post = self.facebook_post.to_dict()

        threads_post: dict[str, Any] | Unset = UNSET
        if not isinstance(self.threads_post, Unset):
            threads_post = self.threads_post.to_dict()

        can_delete_threads_post: bool | None | Unset
        if isinstance(self.can_delete_threads_post, Unset):
            can_delete_threads_post = UNSET
        else:
            can_delete_threads_post = self.can_delete_threads_post

        ad_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ad_context, Unset):
            ad_context = self.ad_context.to_dict()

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

        private_reply_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.private_reply_context, Unset):
            private_reply_context = self.private_reply_context.to_dict()

        suggested_reply: None | str | Unset
        if isinstance(self.suggested_reply, Unset):
            suggested_reply = UNSET
        else:
            suggested_reply = self.suggested_reply

        suggested_reply_similarity: float | None | Unset
        if isinstance(self.suggested_reply_similarity, Unset):
            suggested_reply_similarity = UNSET
        else:
            suggested_reply_similarity = self.suggested_reply_similarity

        suggested_reply_at: None | str | Unset
        if isinstance(self.suggested_reply_at, Unset):
            suggested_reply_at = UNSET
        elif isinstance(self.suggested_reply_at, datetime.datetime):
            suggested_reply_at = self.suggested_reply_at.isoformat()
        else:
            suggested_reply_at = self.suggested_reply_at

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

        is_internal = self.is_internal

        member_avatars: list[str] | None | Unset
        if isinstance(self.member_avatars, Unset):
            member_avatars = UNSET
        elif isinstance(self.member_avatars, list):
            member_avatars = self.member_avatars


        else:
            member_avatars = self.member_avatars

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        summary_at: None | str | Unset
        if isinstance(self.summary_at, Unset):
            summary_at = UNSET
        elif isinstance(self.summary_at, datetime.datetime):
            summary_at = self.summary_at.isoformat()
        else:
            summary_at = self.summary_at

        lead_score: int | None | Unset
        if isinstance(self.lead_score, Unset):
            lead_score = UNSET
        else:
            lead_score = self.lead_score

        lead_score_reasons: None | str | Unset
        if isinstance(self.lead_score_reasons, Unset):
            lead_score_reasons = UNSET
        else:
            lead_score_reasons = self.lead_score_reasons

        lead_score_at: None | str | Unset
        if isinstance(self.lead_score_at, Unset):
            lead_score_at = UNSET
        elif isinstance(self.lead_score_at, datetime.datetime):
            lead_score_at = self.lead_score_at.isoformat()
        else:
            lead_score_at = self.lead_score_at

        messaging_window_mode: None | str | Unset
        if isinstance(self.messaging_window_mode, Unset):
            messaging_window_mode = UNSET
        else:
            messaging_window_mode = self.messaging_window_mode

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

        referral_code: None | str | Unset
        if isinstance(self.referral_code, Unset):
            referral_code = UNSET
        else:
            referral_code = self.referral_code

        assigned_by_referral_code = self.assigned_by_referral_code

        ai_state: None | str | Unset
        if isinstance(self.ai_state, Unset):
            ai_state = UNSET
        else:
            ai_state = self.ai_state

        agent_reply_mode: None | str | Unset
        if isinstance(self.agent_reply_mode, Unset):
            agent_reply_mode = UNSET
        else:
            agent_reply_mode = self.agent_reply_mode

        contact_birth_day: int | None | Unset
        if isinstance(self.contact_birth_day, Unset):
            contact_birth_day = UNSET
        else:
            contact_birth_day = self.contact_birth_day

        contact_birth_month: int | None | Unset
        if isinstance(self.contact_birth_month, Unset):
            contact_birth_month = UNSET
        else:
            contact_birth_month = self.contact_birth_month

        contact_birth_year: int | None | Unset
        if isinstance(self.contact_birth_year, Unset):
            contact_birth_year = UNSET
        else:
            contact_birth_year = self.contact_birth_year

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if channel_account_name is not UNSET:
            field_dict["channelAccountName"] = channel_account_name
        if channel_account_id is not UNSET:
            field_dict["channelAccountId"] = channel_account_id
        if channel_contact_id is not UNSET:
            field_dict["channelContactId"] = channel_contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_avatar_url is not UNSET:
            field_dict["contactAvatarUrl"] = contact_avatar_url
        if contact_channel_user_id is not UNSET:
            field_dict["contactChannelUserId"] = contact_channel_user_id
        if contact_email is not UNSET:
            field_dict["contactEmail"] = contact_email
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if contact_metadata is not UNSET:
            field_dict["contactMetadata"] = contact_metadata
        if linked_crm_contact_id is not UNSET:
            field_dict["linkedCrmContactId"] = linked_crm_contact_id
        if linked_crm_contact_name is not UNSET:
            field_dict["linkedCrmContactName"] = linked_crm_contact_name
        if crm_contact_tier is not UNSET:
            field_dict["crmContactTier"] = crm_contact_tier
        if crm_open_ticket_count is not UNSET:
            field_dict["crmOpenTicketCount"] = crm_open_ticket_count
        if linked_crm_ticket_id is not UNSET:
            field_dict["linkedCrmTicketId"] = linked_crm_ticket_id
        if assigned_agent_id is not UNSET:
            field_dict["assignedAgentId"] = assigned_agent_id
        if assigned_agent_name is not UNSET:
            field_dict["assignedAgentName"] = assigned_agent_name
        if assigned_at is not UNSET:
            field_dict["assignedAt"] = assigned_at
        if unread_count is not UNSET:
            field_dict["unreadCount"] = unread_count
        if bot_attempt_count is not UNSET:
            field_dict["botAttemptCount"] = bot_attempt_count
        if escalation_reason is not UNSET:
            field_dict["escalationReason"] = escalation_reason
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at
        if recent_messages is not UNSET:
            field_dict["recentMessages"] = recent_messages
        if is_pinned is not UNSET:
            field_dict["isPinned"] = is_pinned
        if is_muted is not UNSET:
            field_dict["isMuted"] = is_muted
        if muted_until is not UNSET:
            field_dict["mutedUntil"] = muted_until
        if channel_status is not UNSET:
            field_dict["channelStatus"] = channel_status
        if can_send_message is not UNSET:
            field_dict["canSendMessage"] = can_send_message
        if channel_error_reason is not UNSET:
            field_dict["channelErrorReason"] = channel_error_reason
        if channel_warning is not UNSET:
            field_dict["channelWarning"] = channel_warning
        if channel_token_expires_at is not UNSET:
            field_dict["channelTokenExpiresAt"] = channel_token_expires_at
        if attribution is not UNSET:
            field_dict["attribution"] = attribution
        if linked_crm_lead_id is not UNSET:
            field_dict["linkedCrmLeadId"] = linked_crm_lead_id
        if linked_crm_contact_tags is not UNSET:
            field_dict["linkedCrmContactTags"] = linked_crm_contact_tags
        if crm_lifetime_value is not UNSET:
            field_dict["crmLifetimeValue"] = crm_lifetime_value
        if crm_lifecycle_stage is not UNSET:
            field_dict["crmLifecycleStage"] = crm_lifecycle_stage
        if crm_is_customer is not UNSET:
            field_dict["crmIsCustomer"] = crm_is_customer
        if contact_job_title is not UNSET:
            field_dict["contactJobTitle"] = contact_job_title
        if contact_company_name is not UNSET:
            field_dict["contactCompanyName"] = contact_company_name
        if priority is not UNSET:
            field_dict["priority"] = priority
        if sales_stage is not UNSET:
            field_dict["salesStage"] = sales_stage
        if last_read_by_agent_id is not UNSET:
            field_dict["lastReadByAgentId"] = last_read_by_agent_id
        if last_read_by_agent_name is not UNSET:
            field_dict["lastReadByAgentName"] = last_read_by_agent_name
        if last_read_by_agent_at is not UNSET:
            field_dict["lastReadByAgentAt"] = last_read_by_agent_at
        if tags is not UNSET:
            field_dict["tags"] = tags
        if conversation_kind is not UNSET:
            field_dict["conversationKind"] = conversation_kind
        if is_post_thread is not UNSET:
            field_dict["isPostThread"] = is_post_thread
        if facebook_post is not UNSET:
            field_dict["facebookPost"] = facebook_post
        if threads_post is not UNSET:
            field_dict["threadsPost"] = threads_post
        if can_delete_threads_post is not UNSET:
            field_dict["canDeleteThreadsPost"] = can_delete_threads_post
        if ad_context is not UNSET:
            field_dict["adContext"] = ad_context
        if extracted_phone is not UNSET:
            field_dict["extractedPhone"] = extracted_phone
        if comment_intent is not UNSET:
            field_dict["commentIntent"] = comment_intent
        if comment_handling_status is not UNSET:
            field_dict["commentHandlingStatus"] = comment_handling_status
        if private_reply_context is not UNSET:
            field_dict["privateReplyContext"] = private_reply_context
        if suggested_reply is not UNSET:
            field_dict["suggestedReply"] = suggested_reply
        if suggested_reply_similarity is not UNSET:
            field_dict["suggestedReplySimilarity"] = suggested_reply_similarity
        if suggested_reply_at is not UNSET:
            field_dict["suggestedReplyAt"] = suggested_reply_at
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
        if is_internal is not UNSET:
            field_dict["isInternal"] = is_internal
        if member_avatars is not UNSET:
            field_dict["memberAvatars"] = member_avatars
        if summary is not UNSET:
            field_dict["summary"] = summary
        if summary_at is not UNSET:
            field_dict["summaryAt"] = summary_at
        if lead_score is not UNSET:
            field_dict["leadScore"] = lead_score
        if lead_score_reasons is not UNSET:
            field_dict["leadScoreReasons"] = lead_score_reasons
        if lead_score_at is not UNSET:
            field_dict["leadScoreAt"] = lead_score_at
        if messaging_window_mode is not UNSET:
            field_dict["messagingWindowMode"] = messaging_window_mode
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
        if referral_code is not UNSET:
            field_dict["referralCode"] = referral_code
        if assigned_by_referral_code is not UNSET:
            field_dict["assignedByReferralCode"] = assigned_by_referral_code
        if ai_state is not UNSET:
            field_dict["aiState"] = ai_state
        if agent_reply_mode is not UNSET:
            field_dict["agentReplyMode"] = agent_reply_mode
        if contact_birth_day is not UNSET:
            field_dict["contactBirthDay"] = contact_birth_day
        if contact_birth_month is not UNSET:
            field_dict["contactBirthMonth"] = contact_birth_month
        if contact_birth_year is not UNSET:
            field_dict["contactBirthYear"] = contact_birth_year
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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_ad_context_dto import ConversationAdContextDto # noqa: PLC0415
        from ..models.conversation_attribution_dto import ConversationAttributionDto # noqa: PLC0415
        from ..models.conversation_detail_dto_contact_metadata_type_0 import ConversationDetailDtoContactMetadataType0 # noqa: PLC0415
        from ..models.conversation_tag_summary_dto import ConversationTagSummaryDto # noqa: PLC0415
        from ..models.facebook_post_context_dto import FacebookPostContextDto # noqa: PLC0415
        from ..models.message_dto import MessageDto # noqa: PLC0415
        from ..models.private_reply_context_dto import PrivateReplyContextDto # noqa: PLC0415
        from ..models.threads_post_context_dto import ThreadsPostContextDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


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


        _channel_contact_id = d.pop("channelContactId", UNSET)
        channel_contact_id: UUID | Unset
        if isinstance(_channel_contact_id,  Unset):
            channel_contact_id = UNSET
        else:
            channel_contact_id = UUID(_channel_contact_id)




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


        def _parse_contact_channel_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_channel_user_id = _parse_contact_channel_user_id(d.pop("contactChannelUserId", UNSET))


        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contactEmail", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_contact_metadata(data: object) -> ConversationDetailDtoContactMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contact_metadata_type_0 = ConversationDetailDtoContactMetadataType0.from_dict(data)



                return contact_metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversationDetailDtoContactMetadataType0 | None | Unset, data)

        contact_metadata = _parse_contact_metadata(d.pop("contactMetadata", UNSET))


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


        def _parse_linked_crm_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_crm_contact_name = _parse_linked_crm_contact_name(d.pop("linkedCrmContactName", UNSET))


        def _parse_crm_contact_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_contact_tier = _parse_crm_contact_tier(d.pop("crmContactTier", UNSET))


        def _parse_crm_open_ticket_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        crm_open_ticket_count = _parse_crm_open_ticket_count(d.pop("crmOpenTicketCount", UNSET))


        def _parse_linked_crm_ticket_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_crm_ticket_id_type_0 = UUID(data)



                return linked_crm_ticket_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_crm_ticket_id = _parse_linked_crm_ticket_id(d.pop("linkedCrmTicketId", UNSET))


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


        def _parse_assigned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_at_type_0 = datetime.datetime.fromisoformat(data)



                return assigned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assigned_at = _parse_assigned_at(d.pop("assignedAt", UNSET))


        unread_count = d.pop("unreadCount", UNSET)

        bot_attempt_count = d.pop("botAttemptCount", UNSET)

        def _parse_escalation_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        escalation_reason = _parse_escalation_reason(d.pop("escalationReason", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


        def _parse_recent_messages(data: object) -> list[MessageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recent_messages_type_0 = []
                _recent_messages_type_0 = data
                for recent_messages_type_0_item_data in (_recent_messages_type_0):
                    recent_messages_type_0_item = MessageDto.from_dict(recent_messages_type_0_item_data)



                    recent_messages_type_0.append(recent_messages_type_0_item)

                return recent_messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MessageDto] | None | Unset, data)

        recent_messages = _parse_recent_messages(d.pop("recentMessages", UNSET))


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


        def _parse_channel_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_status = _parse_channel_status(d.pop("channelStatus", UNSET))


        can_send_message = d.pop("canSendMessage", UNSET)

        def _parse_channel_error_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_error_reason = _parse_channel_error_reason(d.pop("channelErrorReason", UNSET))


        channel_warning = d.pop("channelWarning", UNSET)

        def _parse_channel_token_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_token_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return channel_token_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        channel_token_expires_at = _parse_channel_token_expires_at(d.pop("channelTokenExpiresAt", UNSET))


        _attribution = d.pop("attribution", UNSET)
        attribution: ConversationAttributionDto | Unset
        if isinstance(_attribution,  Unset):
            attribution = UNSET
        else:
            attribution = ConversationAttributionDto.from_dict(_attribution)




        def _parse_linked_crm_lead_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_crm_lead_id_type_0 = UUID(data)



                return linked_crm_lead_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_crm_lead_id = _parse_linked_crm_lead_id(d.pop("linkedCrmLeadId", UNSET))


        def _parse_linked_crm_contact_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                linked_crm_contact_tags_type_0 = cast(list[str], data)

                return linked_crm_contact_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        linked_crm_contact_tags = _parse_linked_crm_contact_tags(d.pop("linkedCrmContactTags", UNSET))


        def _parse_crm_lifetime_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        crm_lifetime_value = _parse_crm_lifetime_value(d.pop("crmLifetimeValue", UNSET))


        def _parse_crm_lifecycle_stage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_lifecycle_stage = _parse_crm_lifecycle_stage(d.pop("crmLifecycleStage", UNSET))


        crm_is_customer = d.pop("crmIsCustomer", UNSET)

        def _parse_contact_job_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_job_title = _parse_contact_job_title(d.pop("contactJobTitle", UNSET))


        def _parse_contact_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_company_name = _parse_contact_company_name(d.pop("contactCompanyName", UNSET))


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


        def _parse_last_read_by_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_read_by_agent_id_type_0 = UUID(data)



                return last_read_by_agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        last_read_by_agent_id = _parse_last_read_by_agent_id(d.pop("lastReadByAgentId", UNSET))


        def _parse_last_read_by_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_read_by_agent_name = _parse_last_read_by_agent_name(d.pop("lastReadByAgentName", UNSET))


        def _parse_last_read_by_agent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_read_by_agent_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_read_by_agent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_read_by_agent_at = _parse_last_read_by_agent_at(d.pop("lastReadByAgentAt", UNSET))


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


        def _parse_conversation_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        conversation_kind = _parse_conversation_kind(d.pop("conversationKind", UNSET))


        is_post_thread = d.pop("isPostThread", UNSET)

        _facebook_post = d.pop("facebookPost", UNSET)
        facebook_post: FacebookPostContextDto | Unset
        if isinstance(_facebook_post,  Unset):
            facebook_post = UNSET
        else:
            facebook_post = FacebookPostContextDto.from_dict(_facebook_post)




        _threads_post = d.pop("threadsPost", UNSET)
        threads_post: ThreadsPostContextDto | Unset
        if isinstance(_threads_post,  Unset):
            threads_post = UNSET
        else:
            threads_post = ThreadsPostContextDto.from_dict(_threads_post)




        def _parse_can_delete_threads_post(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_delete_threads_post = _parse_can_delete_threads_post(d.pop("canDeleteThreadsPost", UNSET))


        _ad_context = d.pop("adContext", UNSET)
        ad_context: ConversationAdContextDto | Unset
        if isinstance(_ad_context,  Unset):
            ad_context = UNSET
        else:
            ad_context = ConversationAdContextDto.from_dict(_ad_context)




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


        _private_reply_context = d.pop("privateReplyContext", UNSET)
        private_reply_context: PrivateReplyContextDto | Unset
        if isinstance(_private_reply_context,  Unset):
            private_reply_context = UNSET
        else:
            private_reply_context = PrivateReplyContextDto.from_dict(_private_reply_context)




        def _parse_suggested_reply(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suggested_reply = _parse_suggested_reply(d.pop("suggestedReply", UNSET))


        def _parse_suggested_reply_similarity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        suggested_reply_similarity = _parse_suggested_reply_similarity(d.pop("suggestedReplySimilarity", UNSET))


        def _parse_suggested_reply_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suggested_reply_at_type_0 = datetime.datetime.fromisoformat(data)



                return suggested_reply_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        suggested_reply_at = _parse_suggested_reply_at(d.pop("suggestedReplyAt", UNSET))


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

        is_internal = d.pop("isInternal", UNSET)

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


        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))


        def _parse_summary_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                summary_at_type_0 = datetime.datetime.fromisoformat(data)



                return summary_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        summary_at = _parse_summary_at(d.pop("summaryAt", UNSET))


        def _parse_lead_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lead_score = _parse_lead_score(d.pop("leadScore", UNSET))


        def _parse_lead_score_reasons(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_score_reasons = _parse_lead_score_reasons(d.pop("leadScoreReasons", UNSET))


        def _parse_lead_score_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lead_score_at_type_0 = datetime.datetime.fromisoformat(data)



                return lead_score_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        lead_score_at = _parse_lead_score_at(d.pop("leadScoreAt", UNSET))


        def _parse_messaging_window_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        messaging_window_mode = _parse_messaging_window_mode(d.pop("messagingWindowMode", UNSET))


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


        def _parse_referral_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referral_code = _parse_referral_code(d.pop("referralCode", UNSET))


        assigned_by_referral_code = d.pop("assignedByReferralCode", UNSET)

        def _parse_ai_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ai_state = _parse_ai_state(d.pop("aiState", UNSET))


        def _parse_agent_reply_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_reply_mode = _parse_agent_reply_mode(d.pop("agentReplyMode", UNSET))


        def _parse_contact_birth_day(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contact_birth_day = _parse_contact_birth_day(d.pop("contactBirthDay", UNSET))


        def _parse_contact_birth_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contact_birth_month = _parse_contact_birth_month(d.pop("contactBirthMonth", UNSET))


        def _parse_contact_birth_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        contact_birth_year = _parse_contact_birth_year(d.pop("contactBirthYear", UNSET))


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

        conversation_detail_dto = cls(
            id=id,
            status=status,
            channel_type=channel_type,
            channel_account_name=channel_account_name,
            channel_account_id=channel_account_id,
            channel_contact_id=channel_contact_id,
            contact_name=contact_name,
            contact_avatar_url=contact_avatar_url,
            contact_channel_user_id=contact_channel_user_id,
            contact_email=contact_email,
            contact_phone=contact_phone,
            contact_metadata=contact_metadata,
            linked_crm_contact_id=linked_crm_contact_id,
            linked_crm_contact_name=linked_crm_contact_name,
            crm_contact_tier=crm_contact_tier,
            crm_open_ticket_count=crm_open_ticket_count,
            linked_crm_ticket_id=linked_crm_ticket_id,
            assigned_agent_id=assigned_agent_id,
            assigned_agent_name=assigned_agent_name,
            assigned_at=assigned_at,
            unread_count=unread_count,
            bot_attempt_count=bot_attempt_count,
            escalation_reason=escalation_reason,
            created_at=created_at,
            resolved_at=resolved_at,
            recent_messages=recent_messages,
            is_pinned=is_pinned,
            is_muted=is_muted,
            muted_until=muted_until,
            channel_status=channel_status,
            can_send_message=can_send_message,
            channel_error_reason=channel_error_reason,
            channel_warning=channel_warning,
            channel_token_expires_at=channel_token_expires_at,
            attribution=attribution,
            linked_crm_lead_id=linked_crm_lead_id,
            linked_crm_contact_tags=linked_crm_contact_tags,
            crm_lifetime_value=crm_lifetime_value,
            crm_lifecycle_stage=crm_lifecycle_stage,
            crm_is_customer=crm_is_customer,
            contact_job_title=contact_job_title,
            contact_company_name=contact_company_name,
            priority=priority,
            sales_stage=sales_stage,
            last_read_by_agent_id=last_read_by_agent_id,
            last_read_by_agent_name=last_read_by_agent_name,
            last_read_by_agent_at=last_read_by_agent_at,
            tags=tags,
            conversation_kind=conversation_kind,
            is_post_thread=is_post_thread,
            facebook_post=facebook_post,
            threads_post=threads_post,
            can_delete_threads_post=can_delete_threads_post,
            ad_context=ad_context,
            extracted_phone=extracted_phone,
            comment_intent=comment_intent,
            comment_handling_status=comment_handling_status,
            private_reply_context=private_reply_context,
            suggested_reply=suggested_reply,
            suggested_reply_similarity=suggested_reply_similarity,
            suggested_reply_at=suggested_reply_at,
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
            is_internal=is_internal,
            member_avatars=member_avatars,
            summary=summary,
            summary_at=summary_at,
            lead_score=lead_score,
            lead_score_reasons=lead_score_reasons,
            lead_score_at=lead_score_at,
            messaging_window_mode=messaging_window_mode,
            alias=alias,
            sla_due_at=sla_due_at,
            sla_applicable=sla_applicable,
            sla_excluded=sla_excluded,
            sla_exclusion_reason=sla_exclusion_reason,
            referral_code=referral_code,
            assigned_by_referral_code=assigned_by_referral_code,
            ai_state=ai_state,
            agent_reply_mode=agent_reply_mode,
            contact_birth_day=contact_birth_day,
            contact_birth_month=contact_birth_month,
            contact_birth_year=contact_birth_year,
            bot_keeps_chat=bot_keeps_chat,
            bot_help_needed_at=bot_help_needed_at,
            bot_help_reason=bot_help_reason,
            follow_up_ended_at=follow_up_ended_at,
            zalo_consent_status=zalo_consent_status,
            zalo_consent_until=zalo_consent_until,
            zalo_consent_expires_at=zalo_consent_expires_at,
            zalo_phone_only=zalo_phone_only,
        )

        return conversation_detail_dto

