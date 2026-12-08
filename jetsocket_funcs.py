"""مولّد تلقائياً — مكتبة jetsocket لـ APL.

مكتبة jetsocket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jetsocket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JETSOCKET_FUNCS = {
    "جيتسوكيت_أنواع_أغلق_كود": "jetsocket.types.CloseCode",
    "جيتسوكيت_أنواع_فرام": "jetsocket.types.Frame",
    "جيتسوكيت_أنواع_فرام_اس_نص": "jetsocket.types.Frame.as_text",
    "جيتسوكيت_أنواع_وبكود": "jetsocket.types.Opcode",
    "جيتسوكيت_إحصاءات_كونيكتيون_إحصاءات": "jetsocket.stats.ConnectionStats",
    "جيتسوكيت_باكوف_باكوف_إعداد": "jetsocket.backoff.BackoffConfig",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي": "jetsocket.backoff.BackoffStrategy",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي_اطّلع_تأخير": "jetsocket.backoff.BackoffStrategy.peek_delay",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي_التالي_تأخير": "jetsocket.backoff.BackoffStrategy.next_delay",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي_ريسيت": "jetsocket.backoff.BackoffStrategy.reset",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي_سوكسيس": "jetsocket.backoff.BackoffStrategy.success",
    "جيتسوكيت_باكوف_باكوف_ستراتيجي_ميب_ريسيت": "jetsocket.backoff.BackoffStrategy.maybe_reset",
    "جيتسوكيت_بريسيتس_ترادينج": "jetsocket.presets.trading",
    "جيتسوكيت_بريسيتس_داشبورد": "jetsocket.presets.dashboard",
    "جيتسوكيت_بريسيتس_لم_تدفق": "jetsocket.presets.llm_stream",
    "جيتسوكيت_بريسيتس_مينيمال": "jetsocket.presets.minimal",
    "جيتسوكيت_بوفير_بوفير_إعداد": "jetsocket.buffer.BufferConfig",
    "جيتسوكيت_بوفير_ريبلي_إعداد": "jetsocket.buffer.ReplayConfig",
    "جيتسوكيت_بوفير_ميساج_بوفير": "jetsocket.buffer.MessageBuffer",
    "جيتسوكيت_بوفير_ميساج_بوفير_اسحب": "jetsocket.buffer.MessageBuffer.pop",
    "جيتسوكيت_بوفير_ميساج_بوفير_امسح": "jetsocket.buffer.MessageBuffer.clear",
    "جيتسوكيت_بوفير_ميساج_بوفير_امسح_ديدوب": "jetsocket.buffer.MessageBuffer.clear_dedup",
    "جيتسوكيت_بوفير_ميساج_بوفير_بوش": "jetsocket.buffer.MessageBuffer.push",
    "جيتسوكيت_بوفير_ميساج_بوفير_درين": "jetsocket.buffer.MessageBuffer.drain",
    "جيتسوكيت_بوفير_ميساج_بوفير_درين_ويث_سيكوينسيس": "jetsocket.buffer.MessageBuffer.drain_with_sequences",
    "جيتسوكيت_بوفير_ميساج_بوفير_ريسيت": "jetsocket.buffer.MessageBuffer.reset",
    "جيتسوكيت_بوفير_ميساج_بوفير_هل_دوبليكات": "jetsocket.buffer.MessageBuffer.is_duplicate",
    "جيتسوكيت_بول_بول_إحصاءات": "jetsocket.pool.PoolStats",
    "جيتسوكيت_بول_بوليد_كونيكتيون": "jetsocket.pool.PooledConnection",
    "جيتسوكيت_بول_بوليد_كونيكتيون_ريكف": "jetsocket.pool.PooledConnection.recv",
    "جيتسوكيت_بول_بوليد_كونيكتيون_ريليس": "jetsocket.pool.PooledConnection.release",
    "جيتسوكيت_بول_بوليد_كونيكتيون_سيند": "jetsocket.pool.PooledConnection.send",
    "جيتسوكيت_بول_بوليد_كونيكتيون_سيند_راو": "jetsocket.pool.PooledConnection.send_raw",
    "جيتسوكيت_بول_كونيكتيون_بول": "jetsocket.pool.ConnectionPool",
    "جيتسوكيت_بول_كونيكتيون_بول_أغلق": "jetsocket.pool.ConnectionPool.close",
    "جيتسوكيت_بول_كونيكتيون_بول_إحصاءات": "jetsocket.pool.ConnectionPool.stats",
    "جيتسوكيت_بول_كونيكتيون_بول_إعداد": "jetsocket.pool.ConnectionPoolConfig",
    "جيتسوكيت_بول_كونيكتيون_بول_اكوير": "jetsocket.pool.ConnectionPool.acquire",
    "جيتسوكيت_بول_كونيكتيون_بول_ريليس": "jetsocket.pool.ConnectionPool.release",
    "جيتسوكيت_ترانسبورت_أساس_أساس_ترانسبورت_إعداد": "jetsocket.transport.base.BaseTransportConfig",
    "جيتسوكيت_ترانسبورت_أساس_إنشاء_افتراضي_سل_كونتيكست": "jetsocket.transport.base.create_default_ssl_context",
    "جيتسوكيت_ترانسبورت_أساس_ترانسبورت_بروتوكول": "jetsocket.transport.base.TransportProtocol",
    "جيتسوكيت_ترانسبورت_أساس_مجرد_ترانسبورت": "jetsocket.transport.base.AbstractTransport",
    "جيتسوكيت_ترانسبورت_وري_بارس_وري": "jetsocket.transport.uri.parse_uri",
    "جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI": "jetsocket.transport.uri.WebSocketURI",
    "جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI_ويث_كويري": "jetsocket.transport.uri.WebSocketURI.with_query",
    "جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI_ويث_مسار": "jetsocket.transport.uri.WebSocketURI.with_path",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت": "jetsocket.sync_client.SyncWebSocket",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_أضف_هاندلير": "jetsocket.sync_client.SyncWebSocket.add_handler",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_أغلق": "jetsocket.sync_client.SyncWebSocket.close",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_إحصاءات": "jetsocket.sync_client.SyncWebSocket.stats",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_احذف_هاندلير": "jetsocket.sync_client.SyncWebSocket.remove_handler",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_ريكف": "jetsocket.sync_client.SyncWebSocket.recv",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_سيند": "jetsocket.sync_client.SyncWebSocket.send",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_سيند_راو": "jetsocket.sync_client.SyncWebSocket.send_raw",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_عند": "jetsocket.sync_client.SyncWebSocket.on",
    "جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_كونيكت": "jetsocket.sync_client.SyncWebSocket.connect",
    "جيتسوكيت_تيبيد_إنشاء_تيبيد_ديسيرياليزير": "jetsocket.typed.create_typed_deserializer",
    "جيتسوكيت_تيبيد_تيبيد_ويب_سوكيت": "jetsocket.typed.TypedWebSocket",
    "جيتسوكيت_حالة_كونيكتيون_حالة": "jetsocket.state.ConnectionState",
    "جيتسوكيت_حالة_هل_فاليد_ترانسيتيون": "jetsocket.state.is_valid_transition",
    "جيتسوكيت_كونيكت": "jetsocket.connect",
    "جيتسوكيت_ماناجير_ويب_سوكيت": "jetsocket.manager.WebSocket",
    "جيتسوكيت_ماناجير_ويب_سوكيت_أضف_هاندلير": "jetsocket.manager.WebSocket.add_handler",
    "جيتسوكيت_ماناجير_ويب_سوكيت_أغلق": "jetsocket.manager.WebSocket.close",
    "جيتسوكيت_ماناجير_ويب_سوكيت_إحصاءات": "jetsocket.manager.WebSocket.stats",
    "جيتسوكيت_ماناجير_ويب_سوكيت_احذف_هاندلير": "jetsocket.manager.WebSocket.remove_handler",
    "جيتسوكيت_ماناجير_ويب_سوكيت_ريكف": "jetsocket.manager.WebSocket.recv",
    "جيتسوكيت_ماناجير_ويب_سوكيت_سيند": "jetsocket.manager.WebSocket.send",
    "جيتسوكيت_ماناجير_ويب_سوكيت_سيند_راو": "jetsocket.manager.WebSocket.send_raw",
    "جيتسوكيت_ماناجير_ويب_سوكيت_شغّل": "jetsocket.manager.WebSocket.run",
    "جيتسوكيت_ماناجير_ويب_سوكيت_شغّل_تزامن": "jetsocket.manager.WebSocket.run_sync",
    "جيتسوكيت_ماناجير_ويب_سوكيت_عند": "jetsocket.manager.WebSocket.on",
    "جيتسوكيت_ماناجير_ويب_سوكيت_كونيكت": "jetsocket.manager.WebSocket.connect",
    "جيتسوكيت_مولتيبليكس_سوبسكريبتيون": "jetsocket.multiplex.Subscription",
    "جيتسوكيت_مولتيبليكس_سوبسكريبتيون_أغلق": "jetsocket.multiplex.Subscription.close",
    "جيتسوكيت_مولتيبليكس_سوبسكريبتيون_إحصاءات": "jetsocket.multiplex.Subscription.stats",
    "جيتسوكيت_مولتيبليكس_سوبسكريبتيون_إحصاءات_2": "jetsocket.multiplex.SubscriptionStats",
    "جيتسوكيت_مولتيبليكس_سوبسكريبتيون_ريكف": "jetsocket.multiplex.Subscription.recv",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس": "jetsocket.multiplex.Multiplex",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_أغلق": "jetsocket.multiplex.Multiplex.close",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_إحصاءات": "jetsocket.multiplex.Multiplex.stats",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_إحصاءات_2": "jetsocket.multiplex.MultiplexStats",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_إعداد": "jetsocket.multiplex.MultiplexConfig",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_جلب_سوبسكريبتيون": "jetsocket.multiplex.Multiplex.get_subscription",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_سوبسكريب": "jetsocket.multiplex.Multiplex.subscribe",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_قائمة_سوبسكريبتيونس": "jetsocket.multiplex.Multiplex.list_subscriptions",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_كونيكت": "jetsocket.multiplex.Multiplex.connect",
    "جيتسوكيت_مولتيبليكس_مولتيبليكس_ونسوبسكريب": "jetsocket.multiplex.Multiplex.unsubscribe",
    "جيتسوكيت_هيرتبيت_هيرتبيت_إعداد": "jetsocket.heartbeat.HeartbeatConfig",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير": "jetsocket.heartbeat.HeartbeatManager",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_إيقاف": "jetsocket.heartbeat.HeartbeatManager.stop",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_بدء": "jetsocket.heartbeat.HeartbeatManager.start",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_ريسيت": "jetsocket.heartbeat.HeartbeatManager.reset",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_عند_ابليكاتيون_ميساج": "jetsocket.heartbeat.HeartbeatManager.on_application_message",
    "جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_عند_بونج": "jetsocket.heartbeat.HeartbeatManager.on_pong",
    "جيتسوكيت_يفينتس_بوفير_وفيرفلو_يفينت": "jetsocket.events.BufferOverflowEvent",
    "جيتسوكيت_يفينتس_بونج_يفينت": "jetsocket.events.PongEvent",
    "جيتسوكيت_يفينتس_بينج_يفينت": "jetsocket.events.PingEvent",
    "جيتسوكيت_يفينتس_حالة_تشانج_يفينت": "jetsocket.events.StateChangeEvent",
    "جيتسوكيت_يفينتس_خطأ_يفينت": "jetsocket.events.ErrorEvent",
    "جيتسوكيت_يفينتس_ديسكونيكتيد_يفينت": "jetsocket.events.DisconnectedEvent",
    "جيتسوكيت_يفينتس_راو_ميساج_يفينت": "jetsocket.events.RawMessageEvent",
    "جيتسوكيت_يفينتس_ريبلي_ستارتيد_يفينت": "jetsocket.events.ReplayStartedEvent",
    "جيتسوكيت_يفينتس_ريبلي_كومبليتيد_يفينت": "jetsocket.events.ReplayCompletedEvent",
    "جيتسوكيت_يفينتس_ريكونيكتيد_يفينت": "jetsocket.events.ReconnectedEvent",
    "جيتسوكيت_يفينتس_ريكونيكتينج_يفينت": "jetsocket.events.ReconnectingEvent",
    "جيتسوكيت_يفينتس_كلوسيد_يفينت": "jetsocket.events.ClosedEvent",
    "جيتسوكيت_يفينتس_كلوسينج_يفينت": "jetsocket.events.ClosingEvent",
    "جيتسوكيت_يفينتس_كونيكتيد_يفينت": "jetsocket.events.ConnectedEvent",
    "جيتسوكيت_يفينتس_كونيكتينج_يفينت": "jetsocket.events.ConnectingEvent",
    "جيتسوكيت_يفينتس_ميساج_يفينت": "jetsocket.events.MessageEvent",
    "جيتسوكيت_يفينتس_يفينت_يميتير": "jetsocket.events.EventEmitter",
    "جيتسوكيت_يفينتس_يفينت_يميتير_أضف_هاندلير": "jetsocket.events.EventEmitter.add_handler",
    "جيتسوكيت_يفينتس_يفينت_يميتير_احذف_هاندلير": "jetsocket.events.EventEmitter.remove_handler",
    "جيتسوكيت_يفينتس_يفينت_يميتير_امسح_هاندليرس": "jetsocket.events.EventEmitter.clear_handlers",
    "جيتسوكيت_يفينتس_يفينت_يميتير_عند": "jetsocket.events.EventEmitter.on",
    "جيتسوكيت_يفينتس_يفينت_يميتير_هاندلير_عدد": "jetsocket.events.EventEmitter.handler_count",
    "جيتسوكيت_يفينتس_يفينت_يميتير_يميت_اسينك": "jetsocket.events.EventEmitter.emit_async",
    "جيتسوكيت_يفينتس_يفينت_يميتير_يميت_تزامن": "jetsocket.events.EventEmitter.emit_sync",
    "جيتسوكيت_يكسيبتيونس_أغلق_خطأ": "jetsocket.exceptions.CloseError",
    "جيتسوكيت_يكسيبتيونس_بروتوكول_خطأ": "jetsocket.exceptions.ProtocolError",
    "جيتسوكيت_يكسيبتيونس_بوفير_وفيرفلو_خطأ": "jetsocket.exceptions.BufferOverflowError",
    "جيتسوكيت_يكسيبتيونس_بول_كلوسيد_خطأ": "jetsocket.exceptions.PoolClosedError",
    "جيتسوكيت_يكسيبتيونس_بول_يكسهاوستيد_خطأ": "jetsocket.exceptions.PoolExhaustedError",
    "جيتسوكيت_يكسيبتيونس_جيت_سوكيت_خطأ": "jetsocket.exceptions.JetSocketError",
    "جيتسوكيت_يكسيبتيونس_كونيكتيون_خطأ": "jetsocket.exceptions.ConnectionError",
    "جيتسوكيت_يكسيبتيونس_مهلة_خطأ": "jetsocket.exceptions.TimeoutError",
    "جيتسوكيت_يكسيبتيونس_هاندشاك_خطأ": "jetsocket.exceptions.HandshakeError",
    "جيتسوكيت_يكسيبتيونس_ينفاليد_حالة_خطأ": "jetsocket.exceptions.InvalidStateError",
}

JETSOCKET_CONSTS = {
    "جيتسوكيت_أنواع_TYPE_تشيكينج": "jetsocket.types.TYPE_CHECKING",
    "جيتسوكيت_أنواع_أغلق_كود_BAD_جاتيوي": "jetsocket.types.CloseCode.BAD_GATEWAY",
    "جيتسوكيت_أنواع_أغلق_كود_GOING_AWAY": "jetsocket.types.CloseCode.GOING_AWAY",
    "جيتسوكيت_أنواع_أغلق_كود_NO_ستاتوس": "jetsocket.types.CloseCode.NO_STATUS",
    "جيتسوكيت_أنواع_أغلق_كود_TLS_هاندشاك": "jetsocket.types.CloseCode.TLS_HANDSHAKE",
    "جيتسوكيت_أنواع_أغلق_كود_TRY_AGAIN_LATER": "jetsocket.types.CloseCode.TRY_AGAIN_LATER",
    "جيتسوكيت_أنواع_أغلق_كود_ابنورمال": "jetsocket.types.CloseCode.ABNORMAL",
    "جيتسوكيت_أنواع_أغلق_كود_بروتوكول_ERROR": "jetsocket.types.CloseCode.PROTOCOL_ERROR",
    "جيتسوكيت_أنواع_أغلق_كود_بوليسي_فيولاتيون": "jetsocket.types.CloseCode.POLICY_VIOLATION",
    "جيتسوكيت_أنواع_أغلق_كود_سيرفيك_ريستارت": "jetsocket.types.CloseCode.SERVICE_RESTART",
    "جيتسوكيت_أنواع_أغلق_كود_مانداتوري_يكستينسيون": "jetsocket.types.CloseCode.MANDATORY_EXTENSION",
    "جيتسوكيت_أنواع_أغلق_كود_ميساج_TOO_BIG": "jetsocket.types.CloseCode.MESSAGE_TOO_BIG",
    "جيتسوكيت_أنواع_أغلق_كود_نورمال": "jetsocket.types.CloseCode.NORMAL",
    "جيتسوكيت_أنواع_أغلق_كود_ونسوبورتيد_DATA": "jetsocket.types.CloseCode.UNSUPPORTED_DATA",
    "جيتسوكيت_أنواع_أغلق_كود_ينتيرنال_ERROR": "jetsocket.types.CloseCode.INTERNAL_ERROR",
    "جيتسوكيت_أنواع_أغلق_كود_ينفاليد_بيلود": "jetsocket.types.CloseCode.INVALID_PAYLOAD",
    "جيتسوكيت_أنواع_وبكود_CLOSE": "jetsocket.types.Opcode.CLOSE",
    "جيتسوكيت_أنواع_وبكود_PING": "jetsocket.types.Opcode.PING",
    "جيتسوكيت_أنواع_وبكود_PONG": "jetsocket.types.Opcode.PONG",
    "جيتسوكيت_أنواع_وبكود_TEXT": "jetsocket.types.Opcode.TEXT",
    "جيتسوكيت_أنواع_وبكود_بيناري": "jetsocket.types.Opcode.BINARY",
    "جيتسوكيت_أنواع_وبكود_كونتينواتيون": "jetsocket.types.Opcode.CONTINUATION",
    "جيتسوكيت_إحصاءات_TYPE_تشيكينج": "jetsocket.stats.TYPE_CHECKING",
    "جيتسوكيت_بوفير_TYPE_تشيكينج": "jetsocket.buffer.TYPE_CHECKING",
    "جيتسوكيت_بول_TYPE_تشيكينج": "jetsocket.pool.TYPE_CHECKING",
    "جيتسوكيت_ترانسبورت_أساس_TYPE_تشيكينج": "jetsocket.transport.base.TYPE_CHECKING",
    "جيتسوكيت_تزامن_كلينت_TYPE_تشيكينج": "jetsocket.sync_client.TYPE_CHECKING",
    "جيتسوكيت_تيبيد_TYPE_تشيكينج": "jetsocket.typed.TYPE_CHECKING",
    "جيتسوكيت_ماناجير_TYPE_تشيكينج": "jetsocket.manager.TYPE_CHECKING",
    "جيتسوكيت_مولتيبليكس_TYPE_تشيكينج": "jetsocket.multiplex.TYPE_CHECKING",
    "جيتسوكيت_هيرتبيت_TYPE_تشيكينج": "jetsocket.heartbeat.TYPE_CHECKING",
    "جيتسوكيت_يفينتس_TYPE_تشيكينج": "jetsocket.events.TYPE_CHECKING",
}

IMPORT_MODULES = ['jetsocket', 'jetsocket.backoff', 'jetsocket.buffer', 'jetsocket.events', 'jetsocket.exceptions', 'jetsocket.heartbeat', 'jetsocket.manager', 'jetsocket.multiplex', 'jetsocket.pool', 'jetsocket.presets', 'jetsocket.state', 'jetsocket.stats', 'jetsocket.sync_client', 'jetsocket.transport.base', 'jetsocket.transport.uri', 'jetsocket.typed', 'jetsocket.types']
IMPORT_CHECK = r"(?<![\w.])(?:jetsocket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JETSOCKET_HELP = [
    "# jetsocket - مكتبة jetsocket للغة APL",
]

_JETSOCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jetsocket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JETSOCKET_CONSTS:
        return JETSOCKET_CONSTS[word]
    if word in JETSOCKET_FUNCS:
        return JETSOCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JETSOCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JETSOCKET_TOKEN.sub(_jetsocket_replace, text)
