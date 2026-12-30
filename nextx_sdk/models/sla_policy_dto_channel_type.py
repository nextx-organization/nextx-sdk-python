from typing import Literal

SlaPolicyDtoChannelType = Literal['Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal']

SLA_POLICY_DTO_CHANNEL_TYPE_VALUES: set[SlaPolicyDtoChannelType] = { 'Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal',  }

def check_sla_policy_dto_channel_type(value: str) -> SlaPolicyDtoChannelType:
    if value in SLA_POLICY_DTO_CHANNEL_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SLA_POLICY_DTO_CHANNEL_TYPE_VALUES!r}")
