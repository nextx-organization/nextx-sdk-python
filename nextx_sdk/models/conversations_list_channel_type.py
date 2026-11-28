from typing import Literal

ConversationsListChannelType = Literal['Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal']

CONVERSATIONS_LIST_CHANNEL_TYPE_VALUES: set[ConversationsListChannelType] = { 'Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal',  }

def check_conversations_list_channel_type(value: str) -> ConversationsListChannelType:
    if value in CONVERSATIONS_LIST_CHANNEL_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONVERSATIONS_LIST_CHANNEL_TYPE_VALUES!r}")
