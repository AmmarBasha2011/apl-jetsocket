# مكتبة jetsocket للغة APL

مكتبة jetsocket للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jetsocket`.

## التثبيت

```
عمار مكتبة تحميل jetsocket
```

أو من داخل مشروعك:

```apl
استورد jetsocket
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jetsocket`، فلازم تكون متسطبة:

```
pip install jetsocket
```

## الكلمات اللي بتضيفها

**162 عنصراً عربياً** (الدوال: 130، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتسوكيت_أنواع_أغلق_كود` | `jetsocket.types.CloseCode` | دالة |
| `جيتسوكيت_أنواع_فرام` | `jetsocket.types.Frame` | دالة |
| `جيتسوكيت_أنواع_فرام_اس_نص` | `jetsocket.types.Frame.as_text` | دالة |
| `جيتسوكيت_أنواع_وبكود` | `jetsocket.types.Opcode` | دالة |
| `جيتسوكيت_إحصاءات_كونيكتيون_إحصاءات` | `jetsocket.stats.ConnectionStats` | دالة |
| `جيتسوكيت_باكوف_باكوف_إعداد` | `jetsocket.backoff.BackoffConfig` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي` | `jetsocket.backoff.BackoffStrategy` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي_اطّلع_تأخير` | `jetsocket.backoff.BackoffStrategy.peek_delay` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي_التالي_تأخير` | `jetsocket.backoff.BackoffStrategy.next_delay` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي_ريسيت` | `jetsocket.backoff.BackoffStrategy.reset` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي_سوكسيس` | `jetsocket.backoff.BackoffStrategy.success` | دالة |
| `جيتسوكيت_باكوف_باكوف_ستراتيجي_ميب_ريسيت` | `jetsocket.backoff.BackoffStrategy.maybe_reset` | دالة |
| `جيتسوكيت_بريسيتس_ترادينج` | `jetsocket.presets.trading` | دالة |
| `جيتسوكيت_بريسيتس_داشبورد` | `jetsocket.presets.dashboard` | دالة |
| `جيتسوكيت_بريسيتس_لم_تدفق` | `jetsocket.presets.llm_stream` | دالة |
| `جيتسوكيت_بريسيتس_مينيمال` | `jetsocket.presets.minimal` | دالة |
| `جيتسوكيت_بوفير_بوفير_إعداد` | `jetsocket.buffer.BufferConfig` | دالة |
| `جيتسوكيت_بوفير_ريبلي_إعداد` | `jetsocket.buffer.ReplayConfig` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير` | `jetsocket.buffer.MessageBuffer` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_اسحب` | `jetsocket.buffer.MessageBuffer.pop` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_امسح` | `jetsocket.buffer.MessageBuffer.clear` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_امسح_ديدوب` | `jetsocket.buffer.MessageBuffer.clear_dedup` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_بوش` | `jetsocket.buffer.MessageBuffer.push` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_درين` | `jetsocket.buffer.MessageBuffer.drain` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_درين_ويث_سيكوينسيس` | `jetsocket.buffer.MessageBuffer.drain_with_sequences` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_ريسيت` | `jetsocket.buffer.MessageBuffer.reset` | دالة |
| `جيتسوكيت_بوفير_ميساج_بوفير_هل_دوبليكات` | `jetsocket.buffer.MessageBuffer.is_duplicate` | دالة |
| `جيتسوكيت_بول_بول_إحصاءات` | `jetsocket.pool.PoolStats` | دالة |
| `جيتسوكيت_بول_بوليد_كونيكتيون` | `jetsocket.pool.PooledConnection` | دالة |
| `جيتسوكيت_بول_بوليد_كونيكتيون_ريكف` | `jetsocket.pool.PooledConnection.recv` | دالة |
| `جيتسوكيت_بول_بوليد_كونيكتيون_ريليس` | `jetsocket.pool.PooledConnection.release` | دالة |
| `جيتسوكيت_بول_بوليد_كونيكتيون_سيند` | `jetsocket.pool.PooledConnection.send` | دالة |
| `جيتسوكيت_بول_بوليد_كونيكتيون_سيند_راو` | `jetsocket.pool.PooledConnection.send_raw` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول` | `jetsocket.pool.ConnectionPool` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول_أغلق` | `jetsocket.pool.ConnectionPool.close` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول_إحصاءات` | `jetsocket.pool.ConnectionPool.stats` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول_إعداد` | `jetsocket.pool.ConnectionPoolConfig` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول_اكوير` | `jetsocket.pool.ConnectionPool.acquire` | دالة |
| `جيتسوكيت_بول_كونيكتيون_بول_ريليس` | `jetsocket.pool.ConnectionPool.release` | دالة |
| `جيتسوكيت_ترانسبورت_أساس_أساس_ترانسبورت_إعداد` | `jetsocket.transport.base.BaseTransportConfig` | دالة |
| `جيتسوكيت_ترانسبورت_أساس_إنشاء_افتراضي_سل_كونتيكست` | `jetsocket.transport.base.create_default_ssl_context` | دالة |
| `جيتسوكيت_ترانسبورت_أساس_ترانسبورت_بروتوكول` | `jetsocket.transport.base.TransportProtocol` | دالة |
| `جيتسوكيت_ترانسبورت_أساس_مجرد_ترانسبورت` | `jetsocket.transport.base.AbstractTransport` | دالة |
| `جيتسوكيت_ترانسبورت_وري_بارس_وري` | `jetsocket.transport.uri.parse_uri` | دالة |
| `جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI` | `jetsocket.transport.uri.WebSocketURI` | دالة |
| `جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI_ويث_كويري` | `jetsocket.transport.uri.WebSocketURI.with_query` | دالة |
| `جيتسوكيت_ترانسبورت_وري_ويب_سوكيت_URI_ويث_مسار` | `jetsocket.transport.uri.WebSocketURI.with_path` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت` | `jetsocket.sync_client.SyncWebSocket` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_أضف_هاندلير` | `jetsocket.sync_client.SyncWebSocket.add_handler` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_أغلق` | `jetsocket.sync_client.SyncWebSocket.close` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_إحصاءات` | `jetsocket.sync_client.SyncWebSocket.stats` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_احذف_هاندلير` | `jetsocket.sync_client.SyncWebSocket.remove_handler` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_ريكف` | `jetsocket.sync_client.SyncWebSocket.recv` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_سيند` | `jetsocket.sync_client.SyncWebSocket.send` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_سيند_راو` | `jetsocket.sync_client.SyncWebSocket.send_raw` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_عند` | `jetsocket.sync_client.SyncWebSocket.on` | دالة |
| `جيتسوكيت_تزامن_كلينت_تزامن_ويب_سوكيت_كونيكت` | `jetsocket.sync_client.SyncWebSocket.connect` | دالة |
| `جيتسوكيت_تيبيد_إنشاء_تيبيد_ديسيرياليزير` | `jetsocket.typed.create_typed_deserializer` | دالة |
| `جيتسوكيت_تيبيد_تيبيد_ويب_سوكيت` | `jetsocket.typed.TypedWebSocket` | دالة |
| `جيتسوكيت_حالة_كونيكتيون_حالة` | `jetsocket.state.ConnectionState` | دالة |
| `جيتسوكيت_حالة_هل_فاليد_ترانسيتيون` | `jetsocket.state.is_valid_transition` | دالة |
| `جيتسوكيت_كونيكت` | `jetsocket.connect` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت` | `jetsocket.manager.WebSocket` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_أضف_هاندلير` | `jetsocket.manager.WebSocket.add_handler` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_أغلق` | `jetsocket.manager.WebSocket.close` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_إحصاءات` | `jetsocket.manager.WebSocket.stats` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_احذف_هاندلير` | `jetsocket.manager.WebSocket.remove_handler` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_ريكف` | `jetsocket.manager.WebSocket.recv` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_سيند` | `jetsocket.manager.WebSocket.send` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_سيند_راو` | `jetsocket.manager.WebSocket.send_raw` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_شغّل` | `jetsocket.manager.WebSocket.run` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_شغّل_تزامن` | `jetsocket.manager.WebSocket.run_sync` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_عند` | `jetsocket.manager.WebSocket.on` | دالة |
| `جيتسوكيت_ماناجير_ويب_سوكيت_كونيكت` | `jetsocket.manager.WebSocket.connect` | دالة |
| `جيتسوكيت_مولتيبليكس_سوبسكريبتيون` | `jetsocket.multiplex.Subscription` | دالة |
| `جيتسوكيت_مولتيبليكس_سوبسكريبتيون_أغلق` | `jetsocket.multiplex.Subscription.close` | دالة |
| `جيتسوكيت_مولتيبليكس_سوبسكريبتيون_إحصاءات` | `jetsocket.multiplex.Subscription.stats` | دالة |
| `جيتسوكيت_مولتيبليكس_سوبسكريبتيون_إحصاءات_2` | `jetsocket.multiplex.SubscriptionStats` | دالة |
| `جيتسوكيت_مولتيبليكس_سوبسكريبتيون_ريكف` | `jetsocket.multiplex.Subscription.recv` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس` | `jetsocket.multiplex.Multiplex` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_أغلق` | `jetsocket.multiplex.Multiplex.close` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_إحصاءات` | `jetsocket.multiplex.Multiplex.stats` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_إحصاءات_2` | `jetsocket.multiplex.MultiplexStats` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_إعداد` | `jetsocket.multiplex.MultiplexConfig` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_جلب_سوبسكريبتيون` | `jetsocket.multiplex.Multiplex.get_subscription` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_سوبسكريب` | `jetsocket.multiplex.Multiplex.subscribe` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_قائمة_سوبسكريبتيونس` | `jetsocket.multiplex.Multiplex.list_subscriptions` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_كونيكت` | `jetsocket.multiplex.Multiplex.connect` | دالة |
| `جيتسوكيت_مولتيبليكس_مولتيبليكس_ونسوبسكريب` | `jetsocket.multiplex.Multiplex.unsubscribe` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_إعداد` | `jetsocket.heartbeat.HeartbeatConfig` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير` | `jetsocket.heartbeat.HeartbeatManager` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_إيقاف` | `jetsocket.heartbeat.HeartbeatManager.stop` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_بدء` | `jetsocket.heartbeat.HeartbeatManager.start` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_ريسيت` | `jetsocket.heartbeat.HeartbeatManager.reset` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_عند_ابليكاتيون_ميساج` | `jetsocket.heartbeat.HeartbeatManager.on_application_message` | دالة |
| `جيتسوكيت_هيرتبيت_هيرتبيت_ماناجير_عند_بونج` | `jetsocket.heartbeat.HeartbeatManager.on_pong` | دالة |
| `جيتسوكيت_يفينتس_بوفير_وفيرفلو_يفينت` | `jetsocket.events.BufferOverflowEvent` | دالة |
| `جيتسوكيت_يفينتس_بونج_يفينت` | `jetsocket.events.PongEvent` | دالة |
| `جيتسوكيت_يفينتس_بينج_يفينت` | `jetsocket.events.PingEvent` | دالة |
| `جيتسوكيت_يفينتس_حالة_تشانج_يفينت` | `jetsocket.events.StateChangeEvent` | دالة |
| `جيتسوكيت_يفينتس_خطأ_يفينت` | `jetsocket.events.ErrorEvent` | دالة |
| `جيتسوكيت_يفينتس_ديسكونيكتيد_يفينت` | `jetsocket.events.DisconnectedEvent` | دالة |
| `جيتسوكيت_يفينتس_راو_ميساج_يفينت` | `jetsocket.events.RawMessageEvent` | دالة |
| `جيتسوكيت_يفينتس_ريبلي_ستارتيد_يفينت` | `jetsocket.events.ReplayStartedEvent` | دالة |
| `جيتسوكيت_يفينتس_ريبلي_كومبليتيد_يفينت` | `jetsocket.events.ReplayCompletedEvent` | دالة |
| `جيتسوكيت_يفينتس_ريكونيكتيد_يفينت` | `jetsocket.events.ReconnectedEvent` | دالة |
| `جيتسوكيت_يفينتس_ريكونيكتينج_يفينت` | `jetsocket.events.ReconnectingEvent` | دالة |
| `جيتسوكيت_يفينتس_كلوسيد_يفينت` | `jetsocket.events.ClosedEvent` | دالة |
| `جيتسوكيت_يفينتس_كلوسينج_يفينت` | `jetsocket.events.ClosingEvent` | دالة |
| `جيتسوكيت_يفينتس_كونيكتيد_يفينت` | `jetsocket.events.ConnectedEvent` | دالة |
| `جيتسوكيت_يفينتس_كونيكتينج_يفينت` | `jetsocket.events.ConnectingEvent` | دالة |
| `جيتسوكيت_يفينتس_ميساج_يفينت` | `jetsocket.events.MessageEvent` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير` | `jetsocket.events.EventEmitter` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_أضف_هاندلير` | `jetsocket.events.EventEmitter.add_handler` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_احذف_هاندلير` | `jetsocket.events.EventEmitter.remove_handler` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_امسح_هاندليرس` | `jetsocket.events.EventEmitter.clear_handlers` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_عند` | `jetsocket.events.EventEmitter.on` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_هاندلير_عدد` | `jetsocket.events.EventEmitter.handler_count` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_يميت_اسينك` | `jetsocket.events.EventEmitter.emit_async` | دالة |
| `جيتسوكيت_يفينتس_يفينت_يميتير_يميت_تزامن` | `jetsocket.events.EventEmitter.emit_sync` | دالة |
| `جيتسوكيت_يكسيبتيونس_أغلق_خطأ` | `jetsocket.exceptions.CloseError` | دالة |
| `جيتسوكيت_يكسيبتيونس_بروتوكول_خطأ` | `jetsocket.exceptions.ProtocolError` | دالة |
| `جيتسوكيت_يكسيبتيونس_بوفير_وفيرفلو_خطأ` | `jetsocket.exceptions.BufferOverflowError` | دالة |
| `جيتسوكيت_يكسيبتيونس_بول_كلوسيد_خطأ` | `jetsocket.exceptions.PoolClosedError` | دالة |
| `جيتسوكيت_يكسيبتيونس_بول_يكسهاوستيد_خطأ` | `jetsocket.exceptions.PoolExhaustedError` | دالة |
| `جيتسوكيت_يكسيبتيونس_جيت_سوكيت_خطأ` | `jetsocket.exceptions.JetSocketError` | دالة |
| `جيتسوكيت_يكسيبتيونس_كونيكتيون_خطأ` | `jetsocket.exceptions.ConnectionError` | دالة |
| `جيتسوكيت_يكسيبتيونس_مهلة_خطأ` | `jetsocket.exceptions.TimeoutError` | دالة |
| `جيتسوكيت_يكسيبتيونس_هاندشاك_خطأ` | `jetsocket.exceptions.HandshakeError` | دالة |
| `جيتسوكيت_يكسيبتيونس_ينفاليد_حالة_خطأ` | `jetsocket.exceptions.InvalidStateError` | دالة |
| `جيتسوكيت_أنواع_TYPE_تشيكينج` | `jetsocket.types.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_BAD_جاتيوي` | `jetsocket.types.CloseCode.BAD_GATEWAY` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_GOING_AWAY` | `jetsocket.types.CloseCode.GOING_AWAY` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_NO_ستاتوس` | `jetsocket.types.CloseCode.NO_STATUS` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_TLS_هاندشاك` | `jetsocket.types.CloseCode.TLS_HANDSHAKE` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_TRY_AGAIN_LATER` | `jetsocket.types.CloseCode.TRY_AGAIN_LATER` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_ابنورمال` | `jetsocket.types.CloseCode.ABNORMAL` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_بروتوكول_ERROR` | `jetsocket.types.CloseCode.PROTOCOL_ERROR` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_بوليسي_فيولاتيون` | `jetsocket.types.CloseCode.POLICY_VIOLATION` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_سيرفيك_ريستارت` | `jetsocket.types.CloseCode.SERVICE_RESTART` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_مانداتوري_يكستينسيون` | `jetsocket.types.CloseCode.MANDATORY_EXTENSION` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_ميساج_TOO_BIG` | `jetsocket.types.CloseCode.MESSAGE_TOO_BIG` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_نورمال` | `jetsocket.types.CloseCode.NORMAL` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_ونسوبورتيد_DATA` | `jetsocket.types.CloseCode.UNSUPPORTED_DATA` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_ينتيرنال_ERROR` | `jetsocket.types.CloseCode.INTERNAL_ERROR` | ثابت |
| `جيتسوكيت_أنواع_أغلق_كود_ينفاليد_بيلود` | `jetsocket.types.CloseCode.INVALID_PAYLOAD` | ثابت |
| `جيتسوكيت_أنواع_وبكود_CLOSE` | `jetsocket.types.Opcode.CLOSE` | ثابت |
| `جيتسوكيت_أنواع_وبكود_PING` | `jetsocket.types.Opcode.PING` | ثابت |
| `جيتسوكيت_أنواع_وبكود_PONG` | `jetsocket.types.Opcode.PONG` | ثابت |
| `جيتسوكيت_أنواع_وبكود_TEXT` | `jetsocket.types.Opcode.TEXT` | ثابت |
| `جيتسوكيت_أنواع_وبكود_بيناري` | `jetsocket.types.Opcode.BINARY` | ثابت |
| `جيتسوكيت_أنواع_وبكود_كونتينواتيون` | `jetsocket.types.Opcode.CONTINUATION` | ثابت |
| `جيتسوكيت_إحصاءات_TYPE_تشيكينج` | `jetsocket.stats.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_بوفير_TYPE_تشيكينج` | `jetsocket.buffer.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_بول_TYPE_تشيكينج` | `jetsocket.pool.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_ترانسبورت_أساس_TYPE_تشيكينج` | `jetsocket.transport.base.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_تزامن_كلينت_TYPE_تشيكينج` | `jetsocket.sync_client.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_تيبيد_TYPE_تشيكينج` | `jetsocket.typed.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_ماناجير_TYPE_تشيكينج` | `jetsocket.manager.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_مولتيبليكس_TYPE_تشيكينج` | `jetsocket.multiplex.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_هيرتبيت_TYPE_تشيكينج` | `jetsocket.heartbeat.TYPE_CHECKING` | ثابت |
| `جيتسوكيت_يفينتس_TYPE_تشيكينج` | `jetsocket.events.TYPE_CHECKING` | ثابت |
