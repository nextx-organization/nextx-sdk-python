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
  from ..models.failure_reason_dto import FailureReasonDto





T = TypeVar("T", bound="CallDetailDto")



@_attrs_define
class CallDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    call_uuid: None | str | Unset = UNSET
    """ Mã cuộc gọi trên tổng đài """
    direction: None | str | Unset = UNSET
    """ Chiều cuộc gọi: `inbound` gọi đến, `outbound` gọi đi """
    caller_number: None | str | Unset = UNSET
    """ Số gọi """
    callee_number: None | str | Unset = UNSET
    """ Số được gọi """
    agent_id: None | Unset | UUID = UNSET
    """ Id nhân viên tổng đài """
    agent_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    queue_name: None | str | Unset = UNSET
    """ Tên nhóm trực """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    started_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    answered_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm nghe máy """
    ended_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kết thúc """
    wait_duration_sec: int | None | Unset = UNSET
    """ Thời gian chờ, giây """
    talk_duration_sec: int | None | Unset = UNSET
    """ Thời gian đàm thoại, giây """
    has_recording: bool | Unset = UNSET
    """ Có tệp ghi âm """
    recording_url: None | str | Unset = UNSET
    """ Đường dẫn tệp ghi âm """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    wrap_up_data: Any | Unset = UNSET
    """ Kết quả nhân viên ghi sau cuộc gọi """
    tags: list[str] | None | Unset = UNSET
    """ Các nhãn """
    csat_score: int | None | Unset = UNSET
    """ Điểm khách đánh giá """
    ticket_id: None | Unset | UUID = UNSET
    """ Id phiếu hỗ trợ """
    order_id: None | Unset | UUID = UNSET
    """ Id đơn hàng """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    crm_contact_name: None | str | Unset = UNSET
    """ Tên khách trong CRM """
    crm_contact_tier: None | str | Unset = UNSET
    """ Hạng khách trong CRM """
    open_ticket_count: int | None | Unset = UNSET
    """ Số phiếu hỗ trợ đang mở """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    agent_avatar: None | str | Unset = UNSET
    """ Ảnh nhân viên """
    failure_reason: FailureReasonDto | Unset = UNSET
    channel: None | str | Unset = UNSET
    """ Kênh """
    zalo_oa_name: None | str | Unset = UNSET
    """ Tên Zalo OA """
    zalo_avatar_url: None | str | Unset = UNSET
    """ Ảnh Zalo của khách """
    zalo_oa_id: None | str | Unset = UNSET
    """ Id Zalo OA """
    zalo_uid: None | str | Unset = UNSET
    """ Id Zalo của khách """
    outbound_cid: None | str | Unset = UNSET
    """ Đầu số đã hiện với khách """
    outbound_cid_reason: None | str | Unset = UNSET
    """ Lý do chọn đầu số này """





    def to_dict(self) -> dict[str, Any]:
        from ..models.failure_reason_dto import FailureReasonDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        call_uuid: None | str | Unset
        if isinstance(self.call_uuid, Unset):
            call_uuid = UNSET
        else:
            call_uuid = self.call_uuid

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        caller_number: None | str | Unset
        if isinstance(self.caller_number, Unset):
            caller_number = UNSET
        else:
            caller_number = self.caller_number

        callee_number: None | str | Unset
        if isinstance(self.callee_number, Unset):
            callee_number = UNSET
        else:
            callee_number = self.callee_number

        agent_id: None | str | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        elif isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        agent_name: None | str | Unset
        if isinstance(self.agent_name, Unset):
            agent_name = UNSET
        else:
            agent_name = self.agent_name

        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        queue_name: None | str | Unset
        if isinstance(self.queue_name, Unset):
            queue_name = UNSET
        else:
            queue_name = self.queue_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        answered_at: None | str | Unset
        if isinstance(self.answered_at, Unset):
            answered_at = UNSET
        elif isinstance(self.answered_at, datetime.datetime):
            answered_at = self.answered_at.isoformat()
        else:
            answered_at = self.answered_at

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        wait_duration_sec: int | None | Unset
        if isinstance(self.wait_duration_sec, Unset):
            wait_duration_sec = UNSET
        else:
            wait_duration_sec = self.wait_duration_sec

        talk_duration_sec: int | None | Unset
        if isinstance(self.talk_duration_sec, Unset):
            talk_duration_sec = UNSET
        else:
            talk_duration_sec = self.talk_duration_sec

        has_recording = self.has_recording

        recording_url: None | str | Unset
        if isinstance(self.recording_url, Unset):
            recording_url = UNSET
        else:
            recording_url = self.recording_url

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        wrap_up_data = self.wrap_up_data

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags


        else:
            tags = self.tags

        csat_score: int | None | Unset
        if isinstance(self.csat_score, Unset):
            csat_score = UNSET
        else:
            csat_score = self.csat_score

        ticket_id: None | str | Unset
        if isinstance(self.ticket_id, Unset):
            ticket_id = UNSET
        elif isinstance(self.ticket_id, UUID):
            ticket_id = str(self.ticket_id)
        else:
            ticket_id = self.ticket_id

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        crm_contact_name: None | str | Unset
        if isinstance(self.crm_contact_name, Unset):
            crm_contact_name = UNSET
        else:
            crm_contact_name = self.crm_contact_name

        crm_contact_tier: None | str | Unset
        if isinstance(self.crm_contact_tier, Unset):
            crm_contact_tier = UNSET
        else:
            crm_contact_tier = self.crm_contact_tier

        open_ticket_count: int | None | Unset
        if isinstance(self.open_ticket_count, Unset):
            open_ticket_count = UNSET
        else:
            open_ticket_count = self.open_ticket_count

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        agent_avatar: None | str | Unset
        if isinstance(self.agent_avatar, Unset):
            agent_avatar = UNSET
        else:
            agent_avatar = self.agent_avatar

        failure_reason: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failure_reason, Unset):
            failure_reason = self.failure_reason.to_dict()

        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        zalo_oa_name: None | str | Unset
        if isinstance(self.zalo_oa_name, Unset):
            zalo_oa_name = UNSET
        else:
            zalo_oa_name = self.zalo_oa_name

        zalo_avatar_url: None | str | Unset
        if isinstance(self.zalo_avatar_url, Unset):
            zalo_avatar_url = UNSET
        else:
            zalo_avatar_url = self.zalo_avatar_url

        zalo_oa_id: None | str | Unset
        if isinstance(self.zalo_oa_id, Unset):
            zalo_oa_id = UNSET
        else:
            zalo_oa_id = self.zalo_oa_id

        zalo_uid: None | str | Unset
        if isinstance(self.zalo_uid, Unset):
            zalo_uid = UNSET
        else:
            zalo_uid = self.zalo_uid

        outbound_cid: None | str | Unset
        if isinstance(self.outbound_cid, Unset):
            outbound_cid = UNSET
        else:
            outbound_cid = self.outbound_cid

        outbound_cid_reason: None | str | Unset
        if isinstance(self.outbound_cid_reason, Unset):
            outbound_cid_reason = UNSET
        else:
            outbound_cid_reason = self.outbound_cid_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if call_uuid is not UNSET:
            field_dict["callUuid"] = call_uuid
        if direction is not UNSET:
            field_dict["direction"] = direction
        if caller_number is not UNSET:
            field_dict["callerNumber"] = caller_number
        if callee_number is not UNSET:
            field_dict["calleeNumber"] = callee_number
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if agent_name is not UNSET:
            field_dict["agentName"] = agent_name
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if queue_name is not UNSET:
            field_dict["queueName"] = queue_name
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if answered_at is not UNSET:
            field_dict["answeredAt"] = answered_at
        if ended_at is not UNSET:
            field_dict["endedAt"] = ended_at
        if wait_duration_sec is not UNSET:
            field_dict["waitDurationSec"] = wait_duration_sec
        if talk_duration_sec is not UNSET:
            field_dict["talkDurationSec"] = talk_duration_sec
        if has_recording is not UNSET:
            field_dict["hasRecording"] = has_recording
        if recording_url is not UNSET:
            field_dict["recordingUrl"] = recording_url
        if notes is not UNSET:
            field_dict["notes"] = notes
        if wrap_up_data is not UNSET:
            field_dict["wrapUpData"] = wrap_up_data
        if tags is not UNSET:
            field_dict["tags"] = tags
        if csat_score is not UNSET:
            field_dict["csatScore"] = csat_score
        if ticket_id is not UNSET:
            field_dict["ticketId"] = ticket_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if crm_contact_name is not UNSET:
            field_dict["crmContactName"] = crm_contact_name
        if crm_contact_tier is not UNSET:
            field_dict["crmContactTier"] = crm_contact_tier
        if open_ticket_count is not UNSET:
            field_dict["openTicketCount"] = open_ticket_count
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if agent_avatar is not UNSET:
            field_dict["agentAvatar"] = agent_avatar
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason
        if channel is not UNSET:
            field_dict["channel"] = channel
        if zalo_oa_name is not UNSET:
            field_dict["zaloOaName"] = zalo_oa_name
        if zalo_avatar_url is not UNSET:
            field_dict["zaloAvatarUrl"] = zalo_avatar_url
        if zalo_oa_id is not UNSET:
            field_dict["zaloOaId"] = zalo_oa_id
        if zalo_uid is not UNSET:
            field_dict["zaloUid"] = zalo_uid
        if outbound_cid is not UNSET:
            field_dict["outboundCid"] = outbound_cid
        if outbound_cid_reason is not UNSET:
            field_dict["outboundCidReason"] = outbound_cid_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.failure_reason_dto import FailureReasonDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_call_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        call_uuid = _parse_call_uuid(d.pop("callUuid", UNSET))


        def _parse_direction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        def _parse_caller_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_number = _parse_caller_number(d.pop("callerNumber", UNSET))


        def _parse_callee_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        callee_number = _parse_callee_number(d.pop("calleeNumber", UNSET))


        def _parse_agent_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)



                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId", UNSET))


        def _parse_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_name = _parse_agent_name(d.pop("agentName", UNSET))


        def _parse_queue_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_id_type_0 = UUID(data)



                return queue_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        queue_id = _parse_queue_id(d.pop("queueId", UNSET))


        def _parse_queue_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        queue_name = _parse_queue_name(d.pop("queueName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        def _parse_answered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_at_type_0 = datetime.datetime.fromisoformat(data)



                return answered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        answered_at = _parse_answered_at(d.pop("answeredAt", UNSET))


        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)



                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("endedAt", UNSET))


        def _parse_wait_duration_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_duration_sec = _parse_wait_duration_sec(d.pop("waitDurationSec", UNSET))


        def _parse_talk_duration_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        talk_duration_sec = _parse_talk_duration_sec(d.pop("talkDurationSec", UNSET))


        has_recording = d.pop("hasRecording", UNSET)

        def _parse_recording_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recording_url = _parse_recording_url(d.pop("recordingUrl", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        wrap_up_data = d.pop("wrapUpData", UNSET)

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        def _parse_csat_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        csat_score = _parse_csat_score(d.pop("csatScore", UNSET))


        def _parse_ticket_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ticket_id_type_0 = UUID(data)



                return ticket_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        ticket_id = _parse_ticket_id(d.pop("ticketId", UNSET))


        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_id_type_0 = UUID(data)



                return crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_id = _parse_crm_contact_id(d.pop("crmContactId", UNSET))


        def _parse_crm_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_contact_name = _parse_crm_contact_name(d.pop("crmContactName", UNSET))


        def _parse_crm_contact_tier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_contact_tier = _parse_crm_contact_tier(d.pop("crmContactTier", UNSET))


        def _parse_open_ticket_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        open_ticket_count = _parse_open_ticket_count(d.pop("openTicketCount", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_agent_avatar(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_avatar = _parse_agent_avatar(d.pop("agentAvatar", UNSET))


        _failure_reason = d.pop("failureReason", UNSET)
        failure_reason: FailureReasonDto | Unset
        if isinstance(_failure_reason,  Unset):
            failure_reason = UNSET
        else:
            failure_reason = FailureReasonDto.from_dict(_failure_reason)




        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))


        def _parse_zalo_oa_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_oa_name = _parse_zalo_oa_name(d.pop("zaloOaName", UNSET))


        def _parse_zalo_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_avatar_url = _parse_zalo_avatar_url(d.pop("zaloAvatarUrl", UNSET))


        def _parse_zalo_oa_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_oa_id = _parse_zalo_oa_id(d.pop("zaloOaId", UNSET))


        def _parse_zalo_uid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zalo_uid = _parse_zalo_uid(d.pop("zaloUid", UNSET))


        def _parse_outbound_cid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outbound_cid = _parse_outbound_cid(d.pop("outboundCid", UNSET))


        def _parse_outbound_cid_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outbound_cid_reason = _parse_outbound_cid_reason(d.pop("outboundCidReason", UNSET))


        call_detail_dto = cls(
            id=id,
            call_uuid=call_uuid,
            direction=direction,
            caller_number=caller_number,
            callee_number=callee_number,
            agent_id=agent_id,
            agent_name=agent_name,
            queue_id=queue_id,
            queue_name=queue_name,
            status=status,
            started_at=started_at,
            answered_at=answered_at,
            ended_at=ended_at,
            wait_duration_sec=wait_duration_sec,
            talk_duration_sec=talk_duration_sec,
            has_recording=has_recording,
            recording_url=recording_url,
            notes=notes,
            wrap_up_data=wrap_up_data,
            tags=tags,
            csat_score=csat_score,
            ticket_id=ticket_id,
            order_id=order_id,
            crm_contact_id=crm_contact_id,
            crm_contact_name=crm_contact_name,
            crm_contact_tier=crm_contact_tier,
            open_ticket_count=open_ticket_count,
            created_at=created_at,
            updated_at=updated_at,
            agent_avatar=agent_avatar,
            failure_reason=failure_reason,
            channel=channel,
            zalo_oa_name=zalo_oa_name,
            zalo_avatar_url=zalo_avatar_url,
            zalo_oa_id=zalo_oa_id,
            zalo_uid=zalo_uid,
            outbound_cid=outbound_cid,
            outbound_cid_reason=outbound_cid_reason,
        )

        return call_detail_dto

