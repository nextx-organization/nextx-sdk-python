from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_campaign_request_agent_order import check_create_campaign_request_agent_order
from ..models.create_campaign_request_agent_order import CreateCampaignRequestAgentOrder
from ..models.create_campaign_request_caller_id_mode import check_create_campaign_request_caller_id_mode
from ..models.create_campaign_request_caller_id_mode import CreateCampaignRequestCallerIdMode
from ..models.create_campaign_request_connect_mode import check_create_campaign_request_connect_mode
from ..models.create_campaign_request_connect_mode import CreateCampaignRequestConnectMode
from ..models.create_campaign_request_dialer_mode import check_create_campaign_request_dialer_mode
from ..models.create_campaign_request_dialer_mode import CreateCampaignRequestDialerMode
from ..models.create_campaign_request_owner_outside_group import check_create_campaign_request_owner_outside_group
from ..models.create_campaign_request_owner_outside_group import CreateCampaignRequestOwnerOutsideGroup
from ..models.create_campaign_request_type import check_create_campaign_request_type
from ..models.create_campaign_request_type import CreateCampaignRequestType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.call_window_dto import CallWindowDto
  from ..models.result_set_item_dto import ResultSetItemDto





T = TypeVar("T", bound="CreateCampaignRequest")



@_attrs_define
class CreateCampaignRequest:
    

    name: None | str
    """ Tên """
    concurrent_calls: int
    """ Số cuộc gọi cùng lúc """
    caller_id: None | str
    """ Số điện thoại hiển thị khi gọi ra """
    sip_trunk_id: UUID
    """ Id đường kết nối tổng đài """
    max_attempts: int
    """ Số lần gọi lại tối đa cho mỗi khách """
    retry_delay_min: int
    """ Số phút chờ trước khi gọi lại """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    agent_order: CreateCampaignRequestAgentOrder | Unset = UNSET
    """ Cách chọn nhân viên nhận cuộc: `longest_idle` rảnh lâu nhất, `queue_order` theo thứ tự nhóm """
    owner_first: bool | None | Unset = UNSET
    """ Ưu tiên nối cuộc gọi cho nhân viên phụ trách khách """
    owner_outside_group: CreateCampaignRequestOwnerOutsideGroup | Unset = UNSET
    """ Khi người phụ trách không thuộc nhóm gọi: `skip` bỏ qua, `any` chuyển cho người khác """
    owner_wait_hours: int | None | Unset = UNSET
    """ Số giờ chờ người phụ trách trước khi chuyển người khác """
    customer_ring_sec: int | None | Unset = UNSET
    """ Số giây đổ chuông máy khách """
    agent_ring_sec: int | None | Unset = UNSET
    """ Số giây đổ chuông máy nhân viên """
    max_customer_wait_sec: int | None | Unset = UNSET
    """ Số giây khách chờ tối đa """
    wrapup_sec: int | None | Unset = UNSET
    """ Số giây nghỉ để ghi chú sau mỗi cuộc """
    greeting_audio_id: None | Unset | UUID = UNSET
    """ Id tệp ghi âm lời chào """
    apology_audio_id: None | Unset | UUID = UNSET
    """ Id tệp ghi âm xin lỗi khi không có nhân viên rảnh """
    auto_answer_web: bool | None | Unset = UNSET
    """ Tự nhấc máy trên trình duyệt """
    caller_id_mode: CreateCampaignRequestCallerIdMode | Unset = UNSET
    """ Cách chọn đầu số gọi ra: `shared` dùng chung, `agent` theo nhân viên, `carrier` theo nhà mạng của khách """
    caller_id_daily_cap: int | None | Unset = UNSET
    """ Số cuộc tối đa mỗi ngày trên một đầu số """
    call_window: CallWindowDto | Unset = UNSET
    max_channels: int | None | Unset = UNSET
    """ Số kênh thoại tối đa """
    abandon_cap_pct: float | None | Unset = UNSET
    """ Tỷ lệ cuộc gọi bị bỏ lỡ tối đa cho phép, tính theo % """
    daily_contact_cap: bool | None | Unset = UNSET
    """ Mỗi khách chỉ bị gọi một lần trong ngày """
    crm_filter: Any | Unset = UNSET
    """ Bộ lọc khách CRM; chọn một trong `crmFilter`, `segmentId`, `contactIds` """
    result_set: list[ResultSetItemDto] | None | Unset = UNSET
    """ Các kết quả cuộc gọi để nhân viên chọn """
    connect_mode: CreateCampaignRequestConnectMode | Unset = UNSET
    """ Gọi ai trước: `customer_first` khách, `agent_first` nhân viên """
    type_: CreateCampaignRequestType | Unset = UNSET
    """ Loại """
    dialer_mode: CreateCampaignRequestDialerMode | Unset = UNSET
    """ Cách quay số: `preview` xem trước rồi gọi, `progressive` lần lượt, `power` nhiều cuộc, `predictive` dự đoán
    """
    script_id: None | Unset | UUID = UNSET
    """ Id kịch bản gọi """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.call_window_dto import CallWindowDto # noqa: PLC0415
        from ..models.result_set_item_dto import ResultSetItemDto # noqa: PLC0415
        name: None | str
        name = self.name

        concurrent_calls = self.concurrent_calls

        caller_id: None | str
        caller_id = self.caller_id

        sip_trunk_id = str(self.sip_trunk_id)

        max_attempts = self.max_attempts

        retry_delay_min = self.retry_delay_min

        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        agent_order: str | Unset = UNSET
        if not isinstance(self.agent_order, Unset):
            agent_order = self.agent_order


        owner_first: bool | None | Unset
        if isinstance(self.owner_first, Unset):
            owner_first = UNSET
        else:
            owner_first = self.owner_first

        owner_outside_group: str | Unset = UNSET
        if not isinstance(self.owner_outside_group, Unset):
            owner_outside_group = self.owner_outside_group


        owner_wait_hours: int | None | Unset
        if isinstance(self.owner_wait_hours, Unset):
            owner_wait_hours = UNSET
        else:
            owner_wait_hours = self.owner_wait_hours

        customer_ring_sec: int | None | Unset
        if isinstance(self.customer_ring_sec, Unset):
            customer_ring_sec = UNSET
        else:
            customer_ring_sec = self.customer_ring_sec

        agent_ring_sec: int | None | Unset
        if isinstance(self.agent_ring_sec, Unset):
            agent_ring_sec = UNSET
        else:
            agent_ring_sec = self.agent_ring_sec

        max_customer_wait_sec: int | None | Unset
        if isinstance(self.max_customer_wait_sec, Unset):
            max_customer_wait_sec = UNSET
        else:
            max_customer_wait_sec = self.max_customer_wait_sec

        wrapup_sec: int | None | Unset
        if isinstance(self.wrapup_sec, Unset):
            wrapup_sec = UNSET
        else:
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

        auto_answer_web: bool | None | Unset
        if isinstance(self.auto_answer_web, Unset):
            auto_answer_web = UNSET
        else:
            auto_answer_web = self.auto_answer_web

        caller_id_mode: str | Unset = UNSET
        if not isinstance(self.caller_id_mode, Unset):
            caller_id_mode = self.caller_id_mode


        caller_id_daily_cap: int | None | Unset
        if isinstance(self.caller_id_daily_cap, Unset):
            caller_id_daily_cap = UNSET
        else:
            caller_id_daily_cap = self.caller_id_daily_cap

        call_window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.call_window, Unset):
            call_window = self.call_window.to_dict()

        max_channels: int | None | Unset
        if isinstance(self.max_channels, Unset):
            max_channels = UNSET
        else:
            max_channels = self.max_channels

        abandon_cap_pct: float | None | Unset
        if isinstance(self.abandon_cap_pct, Unset):
            abandon_cap_pct = UNSET
        else:
            abandon_cap_pct = self.abandon_cap_pct

        daily_contact_cap: bool | None | Unset
        if isinstance(self.daily_contact_cap, Unset):
            daily_contact_cap = UNSET
        else:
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

        connect_mode: str | Unset = UNSET
        if not isinstance(self.connect_mode, Unset):
            connect_mode = self.connect_mode


        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        dialer_mode: str | Unset = UNSET
        if not isinstance(self.dialer_mode, Unset):
            dialer_mode = self.dialer_mode


        script_id: None | str | Unset
        if isinstance(self.script_id, Unset):
            script_id = UNSET
        elif isinstance(self.script_id, UUID):
            script_id = str(self.script_id)
        else:
            script_id = self.script_id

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "concurrentCalls": concurrent_calls,
            "callerId": caller_id,
            "sipTrunkId": sip_trunk_id,
            "maxAttempts": max_attempts,
            "retryDelayMin": retry_delay_min,
        })
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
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
        if connect_mode is not UNSET:
            field_dict["connectMode"] = connect_mode
        if type_ is not UNSET:
            field_dict["type"] = type_
        if dialer_mode is not UNSET:
            field_dict["dialerMode"] = dialer_mode
        if script_id is not UNSET:
            field_dict["scriptId"] = script_id
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.call_window_dto import CallWindowDto # noqa: PLC0415
        from ..models.result_set_item_dto import ResultSetItemDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        concurrent_calls = d.pop("concurrentCalls")

        def _parse_caller_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        caller_id = _parse_caller_id(d.pop("callerId"))


        sip_trunk_id = UUID(d.pop("sipTrunkId"))




        max_attempts = d.pop("maxAttempts")

        retry_delay_min = d.pop("retryDelayMin")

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


        _agent_order = d.pop("agentOrder", UNSET)
        agent_order: CreateCampaignRequestAgentOrder | Unset
        if isinstance(_agent_order,  Unset):
            agent_order = UNSET
        else:
            agent_order = check_create_campaign_request_agent_order(_agent_order)




        def _parse_owner_first(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        owner_first = _parse_owner_first(d.pop("ownerFirst", UNSET))


        _owner_outside_group = d.pop("ownerOutsideGroup", UNSET)
        owner_outside_group: CreateCampaignRequestOwnerOutsideGroup | Unset
        if isinstance(_owner_outside_group,  Unset):
            owner_outside_group = UNSET
        else:
            owner_outside_group = check_create_campaign_request_owner_outside_group(_owner_outside_group)




        def _parse_owner_wait_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        owner_wait_hours = _parse_owner_wait_hours(d.pop("ownerWaitHours", UNSET))


        def _parse_customer_ring_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        customer_ring_sec = _parse_customer_ring_sec(d.pop("customerRingSec", UNSET))


        def _parse_agent_ring_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agent_ring_sec = _parse_agent_ring_sec(d.pop("agentRingSec", UNSET))


        def _parse_max_customer_wait_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_customer_wait_sec = _parse_max_customer_wait_sec(d.pop("maxCustomerWaitSec", UNSET))


        def _parse_wrapup_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wrapup_sec = _parse_wrapup_sec(d.pop("wrapupSec", UNSET))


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


        def _parse_auto_answer_web(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_answer_web = _parse_auto_answer_web(d.pop("autoAnswerWeb", UNSET))


        _caller_id_mode = d.pop("callerIdMode", UNSET)
        caller_id_mode: CreateCampaignRequestCallerIdMode | Unset
        if isinstance(_caller_id_mode,  Unset):
            caller_id_mode = UNSET
        else:
            caller_id_mode = check_create_campaign_request_caller_id_mode(_caller_id_mode)




        def _parse_caller_id_daily_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        caller_id_daily_cap = _parse_caller_id_daily_cap(d.pop("callerIdDailyCap", UNSET))


        _call_window = d.pop("callWindow", UNSET)
        call_window: CallWindowDto | Unset
        if isinstance(_call_window,  Unset):
            call_window = UNSET
        else:
            call_window = CallWindowDto.from_dict(_call_window)




        def _parse_max_channels(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_channels = _parse_max_channels(d.pop("maxChannels", UNSET))


        def _parse_abandon_cap_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        abandon_cap_pct = _parse_abandon_cap_pct(d.pop("abandonCapPct", UNSET))


        def _parse_daily_contact_cap(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        daily_contact_cap = _parse_daily_contact_cap(d.pop("dailyContactCap", UNSET))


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


        _connect_mode = d.pop("connectMode", UNSET)
        connect_mode: CreateCampaignRequestConnectMode | Unset
        if isinstance(_connect_mode,  Unset):
            connect_mode = UNSET
        else:
            connect_mode = check_create_campaign_request_connect_mode(_connect_mode)




        _type_ = d.pop("type", UNSET)
        type_: CreateCampaignRequestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_create_campaign_request_type(_type_)




        _dialer_mode = d.pop("dialerMode", UNSET)
        dialer_mode: CreateCampaignRequestDialerMode | Unset
        if isinstance(_dialer_mode,  Unset):
            dialer_mode = UNSET
        else:
            dialer_mode = check_create_campaign_request_dialer_mode(_dialer_mode)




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


        create_campaign_request = cls(
            name=name,
            concurrent_calls=concurrent_calls,
            caller_id=caller_id,
            sip_trunk_id=sip_trunk_id,
            max_attempts=max_attempts,
            retry_delay_min=retry_delay_min,
            queue_id=queue_id,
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
            caller_id_mode=caller_id_mode,
            caller_id_daily_cap=caller_id_daily_cap,
            call_window=call_window,
            max_channels=max_channels,
            abandon_cap_pct=abandon_cap_pct,
            daily_contact_cap=daily_contact_cap,
            crm_filter=crm_filter,
            result_set=result_set,
            connect_mode=connect_mode,
            type_=type_,
            dialer_mode=dialer_mode,
            script_id=script_id,
            start_date=start_date,
            end_date=end_date,
        )

        return create_campaign_request

