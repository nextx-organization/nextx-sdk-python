from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.campaign_detail_dto_agent_order import CampaignDetailDtoAgentOrder
from ..models.campaign_detail_dto_agent_order import check_campaign_detail_dto_agent_order
from ..models.campaign_detail_dto_caller_id_mode import CampaignDetailDtoCallerIdMode
from ..models.campaign_detail_dto_caller_id_mode import check_campaign_detail_dto_caller_id_mode
from ..models.campaign_detail_dto_connect_mode import CampaignDetailDtoConnectMode
from ..models.campaign_detail_dto_connect_mode import check_campaign_detail_dto_connect_mode
from ..models.campaign_detail_dto_owner_outside_group import CampaignDetailDtoOwnerOutsideGroup
from ..models.campaign_detail_dto_owner_outside_group import check_campaign_detail_dto_owner_outside_group
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.call_window_dto import CallWindowDto
  from ..models.campaign_progress_dto import CampaignProgressDto
  from ..models.result_set_item_dto import ResultSetItemDto





T = TypeVar("T", bound="CampaignDetailDto")



@_attrs_define
class CampaignDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: None | str | Unset = UNSET
    """ Loại """
    dialer_mode: None | str | Unset = UNSET
    """ Cách quay số: `preview` xem trước rồi gọi, `progressive` lần lượt, `power` nhiều cuộc, `predictive` dự đoán
    """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    caller_id: None | str | Unset = UNSET
    """ Số điện thoại hiển thị khi gọi ra """
    sip_trunk_id: UUID | Unset = UNSET
    """ Id đường kết nối tổng đài """
    sip_trunk_name: None | str | Unset = UNSET
    """ Tên đường kết nối tổng đài """
    script_id: None | Unset | UUID = UNSET
    """ Id kịch bản gọi """
    script_name: None | str | Unset = UNSET
    """ Tên kịch bản gọi """
    concurrent_calls: int | Unset = UNSET
    """ Số cuộc gọi cùng lúc """
    max_attempts: int | Unset = UNSET
    """ Số lần gọi lại tối đa cho mỗi khách """
    retry_delay_min: int | Unset = UNSET
    """ Số phút chờ trước khi gọi lại """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    progress: CampaignProgressDto | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    queue_name: None | str | Unset = UNSET
    """ Tên nhóm trực """
    agent_order: CampaignDetailDtoAgentOrder | Unset = UNSET
    """ Cách chọn nhân viên nhận cuộc: `longest_idle` rảnh lâu nhất, `queue_order` theo thứ tự nhóm """
    owner_first: bool | Unset = UNSET
    """ Ưu tiên nối cuộc gọi cho nhân viên phụ trách khách """
    owner_outside_group: CampaignDetailDtoOwnerOutsideGroup | Unset = UNSET
    """ Khi người phụ trách không thuộc nhóm gọi: `skip` bỏ qua, `any` chuyển cho người khác """
    owner_wait_hours: int | Unset = UNSET
    """ Số giờ chờ người phụ trách trước khi chuyển người khác """
    customer_ring_sec: int | Unset = UNSET
    """ Số giây đổ chuông máy khách """
    agent_ring_sec: int | Unset = UNSET
    """ Số giây đổ chuông máy nhân viên """
    max_customer_wait_sec: int | Unset = UNSET
    """ Số giây khách chờ tối đa """
    wrapup_sec: int | Unset = UNSET
    """ Số giây nghỉ để ghi chú sau mỗi cuộc """
    greeting_audio_id: None | Unset | UUID = UNSET
    """ Id tệp ghi âm lời chào """
    apology_audio_id: None | Unset | UUID = UNSET
    """ Id tệp ghi âm xin lỗi khi không có nhân viên rảnh """
    auto_answer_web: bool | Unset = UNSET
    """ Tự nhấc máy trên trình duyệt """
    connect_mode: CampaignDetailDtoConnectMode | Unset = UNSET
    """ Gọi ai trước: `customer_first` khách, `agent_first` nhân viên """
    caller_id_mode: CampaignDetailDtoCallerIdMode | Unset = UNSET
    """ Cách chọn đầu số gọi ra: `shared` dùng chung, `agent` theo nhân viên, `carrier` theo nhà mạng của khách """
    caller_id_daily_cap: int | Unset = UNSET
    """ Số cuộc tối đa mỗi ngày trên một đầu số """
    call_window: CallWindowDto | Unset = UNSET
    max_channels: int | Unset = UNSET
    """ Số kênh thoại tối đa """
    abandon_cap_pct: float | Unset = UNSET
    """ Tỷ lệ cuộc gọi bị bỏ lỡ tối đa cho phép, tính theo % """
    daily_contact_cap: bool | Unset = UNSET
    """ Mỗi khách chỉ bị gọi một lần trong ngày """
    crm_filter: Any | Unset = UNSET
    """ Bộ lọc khách CRM; chọn một trong `crmFilter`, `segmentId`, `contactIds` """
    result_set: list[ResultSetItemDto] | None | Unset = UNSET
    """ Các kết quả cuộc gọi để nhân viên chọn """
    total_contacts: int | Unset = UNSET
    """ Tổng số khách """
    pending_contacts: int | Unset = UNSET
    """ Số khách đang chờ gọi """
    done_contacts: int | Unset = UNSET
    """ Số khách đã gọi xong """
    active_run_id: None | Unset | UUID = UNSET
    """ Id lượt đang chạy """
    needs_update: bool | Unset = UNSET
    """ Cần cập nhật cấu hình """





    def to_dict(self) -> dict[str, Any]:
        from ..models.call_window_dto import CallWindowDto # noqa: PLC0415
        from ..models.campaign_progress_dto import CampaignProgressDto # noqa: PLC0415
        from ..models.result_set_item_dto import ResultSetItemDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        dialer_mode: None | str | Unset
        if isinstance(self.dialer_mode, Unset):
            dialer_mode = UNSET
        else:
            dialer_mode = self.dialer_mode

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        caller_id: None | str | Unset
        if isinstance(self.caller_id, Unset):
            caller_id = UNSET
        else:
            caller_id = self.caller_id

        sip_trunk_id: str | Unset = UNSET
        if not isinstance(self.sip_trunk_id, Unset):
            sip_trunk_id = str(self.sip_trunk_id)

        sip_trunk_name: None | str | Unset
        if isinstance(self.sip_trunk_name, Unset):
            sip_trunk_name = UNSET
        else:
            sip_trunk_name = self.sip_trunk_name

        script_id: None | str | Unset
        if isinstance(self.script_id, Unset):
            script_id = UNSET
        elif isinstance(self.script_id, UUID):
            script_id = str(self.script_id)
        else:
            script_id = self.script_id

        script_name: None | str | Unset
        if isinstance(self.script_name, Unset):
            script_name = UNSET
        else:
            script_name = self.script_name

        concurrent_calls = self.concurrent_calls

        max_attempts = self.max_attempts

        retry_delay_min = self.retry_delay_min

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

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

        agent_order: str | Unset = UNSET
        if not isinstance(self.agent_order, Unset):
            agent_order = self.agent_order


        owner_first = self.owner_first

        owner_outside_group: str | Unset = UNSET
        if not isinstance(self.owner_outside_group, Unset):
            owner_outside_group = self.owner_outside_group


        owner_wait_hours = self.owner_wait_hours

        customer_ring_sec = self.customer_ring_sec

        agent_ring_sec = self.agent_ring_sec

        max_customer_wait_sec = self.max_customer_wait_sec

        wrapup_sec = self.wrapup_sec

        greeting_audio_id: None | str | Unset
        if isinstance(self.greeting_audio_id, Unset):
            greeting_audio_id = UNSET
        elif isinstance(self.greeting_audio_id, UUID):
            greeting_audio_id = str(self.greeting_audio_id)
        else:
            greeting_audio_id = self.greeting_audio_id

        apology_audio_id: None | str | Unset
        if isinstance(self.apology_audio_id, Unset):
            apology_audio_id = UNSET
        elif isinstance(self.apology_audio_id, UUID):
            apology_audio_id = str(self.apology_audio_id)
        else:
            apology_audio_id = self.apology_audio_id

        auto_answer_web = self.auto_answer_web

        connect_mode: str | Unset = UNSET
        if not isinstance(self.connect_mode, Unset):
            connect_mode = self.connect_mode


        caller_id_mode: str | Unset = UNSET
        if not isinstance(self.caller_id_mode, Unset):
            caller_id_mode = self.caller_id_mode


        caller_id_daily_cap = self.caller_id_daily_cap

        call_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.call_window, Unset):
            call_window = self.call_window.to_dict()

        max_channels = self.max_channels

        abandon_cap_pct = self.abandon_cap_pct

        daily_contact_cap = self.daily_contact_cap

        crm_filter = self.crm_filter

        result_set: list[dict[str, Any]] | None | Unset
        if isinstance(self.result_set, Unset):
            result_set = UNSET
        elif isinstance(self.result_set, list):
            result_set = []
            for result_set_type_0_item_data in self.result_set:
                result_set_type_0_item = result_set_type_0_item_data.to_dict()
                result_set.append(result_set_type_0_item)


        else:
            result_set = self.result_set

        total_contacts = self.total_contacts

        pending_contacts = self.pending_contacts

        done_contacts = self.done_contacts

        active_run_id: None | str | Unset
        if isinstance(self.active_run_id, Unset):
            active_run_id = UNSET
        elif isinstance(self.active_run_id, UUID):
            active_run_id = str(self.active_run_id)
        else:
            active_run_id = self.active_run_id

        needs_update = self.needs_update


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if dialer_mode is not UNSET:
            field_dict["dialerMode"] = dialer_mode
        if status is not UNSET:
            field_dict["status"] = status
        if caller_id is not UNSET:
            field_dict["callerId"] = caller_id
        if sip_trunk_id is not UNSET:
            field_dict["sipTrunkId"] = sip_trunk_id
        if sip_trunk_name is not UNSET:
            field_dict["sipTrunkName"] = sip_trunk_name
        if script_id is not UNSET:
            field_dict["scriptId"] = script_id
        if script_name is not UNSET:
            field_dict["scriptName"] = script_name
        if concurrent_calls is not UNSET:
            field_dict["concurrentCalls"] = concurrent_calls
        if max_attempts is not UNSET:
            field_dict["maxAttempts"] = max_attempts
        if retry_delay_min is not UNSET:
            field_dict["retryDelayMin"] = retry_delay_min
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if progress is not UNSET:
            field_dict["progress"] = progress
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if queue_name is not UNSET:
            field_dict["queueName"] = queue_name
        if agent_order is not UNSET:
            field_dict["agentOrder"] = agent_order
        if owner_first is not UNSET:
            field_dict["ownerFirst"] = owner_first
        if owner_outside_group is not UNSET:
            field_dict["ownerOutsideGroup"] = owner_outside_group
        if owner_wait_hours is not UNSET:
            field_dict["ownerWaitHours"] = owner_wait_hours
        if customer_ring_sec is not UNSET:
            field_dict["customerRingSec"] = customer_ring_sec
        if agent_ring_sec is not UNSET:
            field_dict["agentRingSec"] = agent_ring_sec
        if max_customer_wait_sec is not UNSET:
            field_dict["maxCustomerWaitSec"] = max_customer_wait_sec
        if wrapup_sec is not UNSET:
            field_dict["wrapupSec"] = wrapup_sec
        if greeting_audio_id is not UNSET:
            field_dict["greetingAudioId"] = greeting_audio_id
        if apology_audio_id is not UNSET:
            field_dict["apologyAudioId"] = apology_audio_id
        if auto_answer_web is not UNSET:
            field_dict["autoAnswerWeb"] = auto_answer_web
        if connect_mode is not UNSET:
            field_dict["connectMode"] = connect_mode
        if caller_id_mode is not UNSET:
            field_dict["callerIdMode"] = caller_id_mode
        if caller_id_daily_cap is not UNSET:
            field_dict["callerIdDailyCap"] = caller_id_daily_cap
        if call_window is not UNSET:
            field_dict["callWindow"] = call_window
        if max_channels is not UNSET:
            field_dict["maxChannels"] = max_channels
        if abandon_cap_pct is not UNSET:
            field_dict["abandonCapPct"] = abandon_cap_pct
        if daily_contact_cap is not UNSET:
            field_dict["dailyContactCap"] = daily_contact_cap
        if crm_filter is not UNSET:
            field_dict["crmFilter"] = crm_filter
        if result_set is not UNSET:
            field_dict["resultSet"] = result_set
        if total_contacts is not UNSET:
            field_dict["totalContacts"] = total_contacts
        if pending_contacts is not UNSET:
            field_dict["pendingContacts"] = pending_contacts
        if done_contacts is not UNSET:
            field_dict["doneContacts"] = done_contacts
        if active_run_id is not UNSET:
            field_dict["activeRunId"] = active_run_id
        if needs_update is not UNSET:
            field_dict["needsUpdate"] = needs_update

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_window_dto import CallWindowDto # noqa: PLC0415
        from ..models.campaign_progress_dto import CampaignProgressDto # noqa: PLC0415
        from ..models.result_set_item_dto import ResultSetItemDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_dialer_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dialer_mode = _parse_dialer_mode(d.pop("dialerMode", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id = _parse_caller_id(d.pop("callerId", UNSET))


        _sip_trunk_id = d.pop("sipTrunkId", UNSET)
        sip_trunk_id: UUID | Unset
        if isinstance(_sip_trunk_id,  Unset):
            sip_trunk_id = UNSET
        else:
            sip_trunk_id = UUID(_sip_trunk_id)




        def _parse_sip_trunk_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sip_trunk_name = _parse_sip_trunk_name(d.pop("sipTrunkName", UNSET))


        def _parse_script_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                script_id_type_0 = UUID(data)



                return script_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        script_id = _parse_script_id(d.pop("scriptId", UNSET))


        def _parse_script_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_name = _parse_script_name(d.pop("scriptName", UNSET))


        concurrent_calls = d.pop("concurrentCalls", UNSET)

        max_attempts = d.pop("maxAttempts", UNSET)

        retry_delay_min = d.pop("retryDelayMin", UNSET)

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        _progress = d.pop("progress", UNSET)
        progress: CampaignProgressDto | Unset
        if isinstance(_progress,  Unset):
            progress = UNSET
        else:
            progress = CampaignProgressDto.from_dict(_progress)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        _agent_order = d.pop("agentOrder", UNSET)
        agent_order: CampaignDetailDtoAgentOrder | Unset
        if isinstance(_agent_order,  Unset):
            agent_order = UNSET
        else:
            agent_order = check_campaign_detail_dto_agent_order(_agent_order)




        owner_first = d.pop("ownerFirst", UNSET)

        _owner_outside_group = d.pop("ownerOutsideGroup", UNSET)
        owner_outside_group: CampaignDetailDtoOwnerOutsideGroup | Unset
        if isinstance(_owner_outside_group,  Unset):
            owner_outside_group = UNSET
        else:
            owner_outside_group = check_campaign_detail_dto_owner_outside_group(_owner_outside_group)




        owner_wait_hours = d.pop("ownerWaitHours", UNSET)

        customer_ring_sec = d.pop("customerRingSec", UNSET)

        agent_ring_sec = d.pop("agentRingSec", UNSET)

        max_customer_wait_sec = d.pop("maxCustomerWaitSec", UNSET)

        wrapup_sec = d.pop("wrapupSec", UNSET)

        def _parse_greeting_audio_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                greeting_audio_id_type_0 = UUID(data)



                return greeting_audio_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        greeting_audio_id = _parse_greeting_audio_id(d.pop("greetingAudioId", UNSET))


        def _parse_apology_audio_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                apology_audio_id_type_0 = UUID(data)



                return apology_audio_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        apology_audio_id = _parse_apology_audio_id(d.pop("apologyAudioId", UNSET))


        auto_answer_web = d.pop("autoAnswerWeb", UNSET)

        _connect_mode = d.pop("connectMode", UNSET)
        connect_mode: CampaignDetailDtoConnectMode | Unset
        if isinstance(_connect_mode,  Unset):
            connect_mode = UNSET
        else:
            connect_mode = check_campaign_detail_dto_connect_mode(_connect_mode)




        _caller_id_mode = d.pop("callerIdMode", UNSET)
        caller_id_mode: CampaignDetailDtoCallerIdMode | Unset
        if isinstance(_caller_id_mode,  Unset):
            caller_id_mode = UNSET
        else:
            caller_id_mode = check_campaign_detail_dto_caller_id_mode(_caller_id_mode)




        caller_id_daily_cap = d.pop("callerIdDailyCap", UNSET)

        _call_window = d.pop("callWindow", UNSET)
        call_window: CallWindowDto | Unset
        if isinstance(_call_window,  Unset):
            call_window = UNSET
        else:
            call_window = CallWindowDto.from_dict(_call_window)




        max_channels = d.pop("maxChannels", UNSET)

        abandon_cap_pct = d.pop("abandonCapPct", UNSET)

        daily_contact_cap = d.pop("dailyContactCap", UNSET)

        crm_filter = d.pop("crmFilter", UNSET)

        def _parse_result_set(data: object) -> list[ResultSetItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                result_set_type_0 = []
                _result_set_type_0 = data
                for result_set_type_0_item_data in (_result_set_type_0):
                    result_set_type_0_item = ResultSetItemDto.from_dict(result_set_type_0_item_data)



                    result_set_type_0.append(result_set_type_0_item)

                return result_set_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ResultSetItemDto] | None | Unset, data)

        result_set = _parse_result_set(d.pop("resultSet", UNSET))


        total_contacts = d.pop("totalContacts", UNSET)

        pending_contacts = d.pop("pendingContacts", UNSET)

        done_contacts = d.pop("doneContacts", UNSET)

        def _parse_active_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                active_run_id_type_0 = UUID(data)



                return active_run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        active_run_id = _parse_active_run_id(d.pop("activeRunId", UNSET))


        needs_update = d.pop("needsUpdate", UNSET)

        campaign_detail_dto = cls(
            id=id,
            name=name,
            type_=type_,
            dialer_mode=dialer_mode,
            status=status,
            caller_id=caller_id,
            sip_trunk_id=sip_trunk_id,
            sip_trunk_name=sip_trunk_name,
            script_id=script_id,
            script_name=script_name,
            concurrent_calls=concurrent_calls,
            max_attempts=max_attempts,
            retry_delay_min=retry_delay_min,
            start_date=start_date,
            end_date=end_date,
            progress=progress,
            created_at=created_at,
            queue_id=queue_id,
            queue_name=queue_name,
            agent_order=agent_order,
            owner_first=owner_first,
            owner_outside_group=owner_outside_group,
            owner_wait_hours=owner_wait_hours,
            customer_ring_sec=customer_ring_sec,
            agent_ring_sec=agent_ring_sec,
            max_customer_wait_sec=max_customer_wait_sec,
            wrapup_sec=wrapup_sec,
            greeting_audio_id=greeting_audio_id,
            apology_audio_id=apology_audio_id,
            auto_answer_web=auto_answer_web,
            connect_mode=connect_mode,
            caller_id_mode=caller_id_mode,
            caller_id_daily_cap=caller_id_daily_cap,
            call_window=call_window,
            max_channels=max_channels,
            abandon_cap_pct=abandon_cap_pct,
            daily_contact_cap=daily_contact_cap,
            crm_filter=crm_filter,
            result_set=result_set,
            total_contacts=total_contacts,
            pending_contacts=pending_contacts,
            done_contacts=done_contacts,
            active_run_id=active_run_id,
            needs_update=needs_update,
        )

        return campaign_detail_dto

