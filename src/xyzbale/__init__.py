"""XyzBale: a friendly Python client for Bale accounts.

This package combines two independent engines that were verified to coexist
safely in one process (separate protobuf descriptor pools, no symbol clashes):

- ``xyzbale_core`` (the "superapp" engine, forked from balenova): a reverse-engineered
  client for real user (userbot) sessions, with full coverage of Bale's web protocol
  (690+ RPCs), wallet/banking/gift-packet methods, LiveKit voice & video calls,
  an FSM for multi-step conversations, inline/reply keyboards, and dual
  Telethon-style (``events.NewMessage``) / Pyrogram-style (``filters``) event syntax.
- ``xyzbale_botapi`` (vendored from Balethon, MIT-licensed): the official Bale Bot API
  client (bot tokens from BotFather) with payments, stickers, invite links, bot
  commands, webhooks/polling, plus Balethon's own lighter phone-number userbot mode.

``Client`` below is a small factory that picks the right engine based on how it is
called, so a person only ever imports ``xyzbale``.
"""

from xyzbale_botapi import conditions as bot_conditions
from xyzbale_botapi import objects as bot_objects
from xyzbale_botapi.client import Client as BotApiClient
from xyzbale_core import enums, events, filters, types
from xyzbale_core.api import ProtocolAPI
from xyzbale_core.client import Client as SuperAppClient
from xyzbale_core.errors import (
    AuthenticationError,
    BaleError,
    BaleRpcError,
    ClientStateError,
    RpcStatus,
)
from xyzbale_core.events import (
    MessageEdited,
    MessageSent,
    NewMessage,
    RawUpdate,
    Update,
)
from xyzbale_core.filters import Filter
from xyzbale_core.fsm import FSMContext, MemoryStorage, State, StatesGroup
from xyzbale_core.keyboards import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
)
from xyzbale_core.methods import METHODS
from xyzbale_core.models import (
    CallMode,
    CallRecordQuality,
    Chat,
    ChatType,
    DefaultResponse,
    GiftOpening,
    GiftPacket,
    GivingType,
    Message,
    OtherMessage,
    PacketResponse,
    PeerSource,
    PrivacyStatus,
    PrivacyType,
    ReportKind,
    User,
    Wallet,
    WalletResponse,
    Winner,
    chat_id_to_peer_id,
    chat_type_to_peer_type,
    convert_chat_id,
    model_to_dict,
    model_to_json,
    parse_chat_id,
    peer_id_to_chat_id,
    toggle_chat_id,
)
from xyzbale_core.proto import schema as pb
from xyzbale_core.recovered import (
    RECOVERED_METHODS,
    RECOVERED_RPCS,
    RecoveredAPI,
    RecoveredService,
)
from xyzbale_core.rtc import (
    CallRtcConnection,
    CallRtcPermissions,
    LiveKitJoinRequest,
    call_rtc_connection_from_group_call,
    decode_livekit_join_request,
    parse_call_wss_url,
)
from xyzbale_core.services import ALL_RPCS, SERVICE_CLASSES
from xyzbale_core.session import Session

__version__ = "0.6.0"


## Design note on why there is no single "smart" Client here:
##
## An earlier version of this facade tried to make `Client(...)` auto-detect
## whether you meant the superapp engine or the official Bot API engine, based
## on the shape of the credential you passed in. That was dropped: both engines
## accept an overlapping "<digits>:<rest>"-style string (a bot token vs. a
## "<user_id>:<jwt>" superapp session string look the same at a glance), so the
## guess could silently hand you the wrong engine. Worse, it changed what the
## plain `Client(credential)` constructor meant, breaking every existing script
## written against the superapp engine. So:
##
## - `Client` IS the superapp engine (`xyzbale_core`), unchanged, exactly as it
##   was before `xyzbale_botapi` existed. `Client(credential)`, `Client.from_firefox()`,
##   `Client.from_chromium()`, `Client.from_browser()` all behave exactly as before.
## - `BotApiClient` is the official Bale Bot API / light phone-userbot engine,
##   vendored from Balethon. Construct it explicitly: `BotApiClient(token)` or
##   `BotApiClient(phone_number)`.
##
## Both are always available from `import xyzbale`; pick the one you mean by name.
Client = SuperAppClient
BaleClient = Client

__all__ = [
    "ALL_RPCS",
    "METHODS",
    "RECOVERED_METHODS",
    "RECOVERED_RPCS",
    "SERVICE_CLASSES",
    "AuthenticationError",
    "BaleClient",
    "BaleError",
    "BaleRpcError",
    "BotApiClient",
    "CallMode",
    "CallRecordQuality",
    "CallRtcConnection",
    "CallRtcPermissions",
    "Chat",
    "ChatType",
    "Client",
    "ClientStateError",
    "DefaultResponse",
    "FSMContext",
    "Filter",
    "GiftOpening",
    "GiftPacket",
    "GivingType",
    "InlineKeyboardButton",
    "InlineKeyboardMarkup",
    "KeyboardButton",
    "LiveKitJoinRequest",
    "MemoryStorage",
    "Message",
    "MessageEdited",
    "MessageSent",
    "NewMessage",
    "OtherMessage",
    "PacketResponse",
    "PeerSource",
    "PrivacyStatus",
    "PrivacyType",
    "ProtocolAPI",
    "RawUpdate",
    "RecoveredAPI",
    "RecoveredService",
    "ReplyKeyboardMarkup",
    "ReplyKeyboardRemove",
    "ReportKind",
    "RpcStatus",
    "Session",
    "State",
    "StatesGroup",
    "SuperAppClient",
    "Update",
    "User",
    "Wallet",
    "WalletResponse",
    "Winner",
    "bot_conditions",
    "bot_objects",
    "call_rtc_connection_from_group_call",
    "chat_id_to_peer_id",
    "chat_type_to_peer_type",
    "convert_chat_id",
    "decode_livekit_join_request",
    "enums",
    "events",
    "filters",
    "model_to_dict",
    "model_to_json",
    "parse_call_wss_url",
    "parse_chat_id",
    "pb",
    "peer_id_to_chat_id",
    "toggle_chat_id",
    "types",
]
