# 华为认证 · OSPF 间隔复习卡组

> 共 543 张卡片 · 来源：《华为认证培训》OSPF 系列课件 · 生成于 2026-12-26T23:31:53+08:00

## 01 OSPF基础（24 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| B01 | OSPF 是基于什么算法的路由协议？用什么作为选路度量？ | 链路状态路由协议，使用 SPF（最短路径优先）算法；以「累计链路开销 Cost」作为度量值。 | 对比：RIP 是距离矢量协议。 |
| B02 | OSPF 报文封装在什么协议中？IP 头部协议号是多少？ | 直接封装在 IP 报文中（不是 TCP/UDP），IP 协议号为 89。 |  |
| B03 | OSPF 五种报文类型及各自作用？ | 1 Hello：发现并维护邻居；2 DD：交互 LSDB 摘要；3 LSR：请求特定 LSA；4 LSU：发送详细 LSA；5 LSAck：确认 LSA。 |  |
| B04 | Hello 报文中 HelloInterval、RouterDeadInterval 的默认值及关系？ | HelloInterval 默认 10s；RouterDeadInterval 默认 40s，为 Hello 间隔的 4 倍。 | P2P、Broadcast 接口缺省 10s；同一接口上邻居失效时间是 Hello 间隔的 4 倍。 |
| B05 | Hello 报文 Options 字段中 E、MC、N/P 位分别表示什么？ | E：是否支持外部路由；MC：是否支持组播转发；N/P：是否为 NSSA 区域（NSSA 标志位）。 | Router Priority 默认为 1，置为 0 表示不参与 DR/BDR 选举。 |
| B06 | OSPF 邻居状态机的 7 种状态，按顺序说出。 | Down → Init → 2-Way → ExStart → Exchange → Loading → Full。 |  |
| B07 | 邻居状态由 Down 变为 Init、由 Init 变为 2-Way 的判定依据分别是什么？ | 收到 Hello 但邻居列表中没有自己的 Router ID → Init；在邻居 Hello 的 Neighbor 列表中看到自己的 Router ID → 2-Way。 |  |
| B08 | ExStart 状态完成什么工作？主从如何确定？ | 通过 DD 报文协商主从关系；Router ID 大的一方成为 Master（MS=1）。 | 目的：由 Master 控制后续 DD 报文序列号，保证可靠传输。 |
| B09 | DD 报文中 I、M、MS 三个标志位分别表示什么？ | I=1：第一个 DD 报文；M=1：后面还有 DD 报文（最后一个 M=0）；MS=1：发送方是 Master。 |  |
| B10 | OSPF 邻居关系和邻接关系的区别是什么？ | 邻居关系由 Hello 报文建立（2-Way 即可）；邻接关系需通过 DD、LSR、LSU、LSAck 完成 LSDB 同步（到达 Full）。 |  |
| B11 | Broadcast / NBMA 网络中，谁和谁建立邻接关系？谁之间只建邻居关系？ | DR 与 BDR、DRother 建邻接；BDR 与 DR、DRother 建邻接；DRother 之间只建邻居关系（2-Way），不交换链路状态。P2P、P2MP 网络中邻居之间都建邻接。 |  |
| B12 | MA 网络为什么要选举 DR 和 BDR？ | 避免 n(n-1)/2 个邻接关系及重复的 LSA 泛洪；DR 负责建立维护邻接并同步 LSA，BDR 作为备份，DR 失效时快速接管。 |  |
| B13 | DR/BDR 的选举规则有哪些？ | 基于接口选举、非抢占；接口 DR 优先级大者优先（默认 1，0 不参与）；优先级相等时 Router ID 大者优先；新加入设备不能直接成为 DR/BDR。 |  |
| B14 | OSPF 四种网络类型，是否选举 DR？接口缺省网络类型如何确定？ | Broadcast、P2P、NBMA、P2MP；Broadcast/NBMA 选举 DR，P2P/P2MP 不选。以太网接口缺省 Broadcast，串口（PPP/HDLC）缺省 P2P；P2MP 需手工指定。 |  |
| B15 | OSPF 的 Router ID 选举规则？ | 优先手工配置 router-id；未配置时取 Loopback 接口中最大的 IP；没有 Loopback 则取物理接口中最大的 IP。 | Router ID 是 32 位无符号整数，唯一标识 OSPF 路由器。 |
| B16 | OSPF 接口 Cost 如何计算？什么是累计 Cost？参考带宽默认是多少？ | 接口 Cost = 参考带宽 ÷ 接口带宽，参考带宽缺省 100 Mbit/s（可配置）；累计 Cost 是流量从源网段到目的网段经过的所有路由器出接口 Cost 之和。 |  |
| B17 | OSPF 三张表分别用什么命令查看？ | 邻居表 display ospf peer；LSDB display ospf lsdb；OSPF 路由表 display ospf routing。 | display ospf interface 查看接口信息；OSPF 路由表与全局路由表是两张表。 |
| B18 | 在 OSPF 中使能接口的两种方式？优先级如何？ | 区域视图下 network 网段 反掩码；接口视图下 ospf enable process-id area area-id。ospf enable 的优先级高于 network。 | 接口满足条件：接口掩码长度≥network 掩码长度，且主 IP 在指定网段范围内。 |
| B19 | 两端 OSPF 进程号不一致能否建立邻接？建立邻居必须一致的参数有哪些？ | 能。进程号是本地概念。需一致：HelloInterval、RouterDeadInterval、Area ID、认证模式与口令，Broadcast/NBMA 中掩码也要一致。 |  |
| B20 | DD 报文的 MTU 字段有什么作用？华为设备默认是否检查？ | 指示接口不分片时最大可发 IP 报文长度；收到的 DD 报文中 MTU 与本端不一致则丢弃该 DD。华为设备缺省未开启 MTU 检查。 |  |
| B21 | OSPF 使用哪两个组播地址？分别对应什么？ | 224.0.0.5（AllSPFRouters，所有 OSPF 路由器）；224.0.0.6（AllDRouters，DR/BDR 监听）。 |  |
| SB07_1 | 邻居状态由 Down 变为 Init 的判定依据是什么？ | 收到邻居的 Hello 报文，但邻居 Hello 的邻居列表中没有自己的 Router ID → 状态变为 Init。 | 从 B07 拆出的单问卡 |
| SB07_2 | 邻居状态由 Init 变为 2-Way 的判定依据是什么？ | 在邻居 Hello 的 Neighbor 列表中看到自己的 Router ID → 状态变为 2-Way。 | 从 B07 拆出的单问卡 |
| SB01_补1 | OSPF 用什么作为选路度量值？ | 以「累计链路开销 Cost」作为度量值。 | 从 B01 补拆的单问卡 |

## 02 LSA与路由计算（25 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| C01 | OSPF 的 1、2、3、4、5、7 类 LSA 分别叫什么？由谁产生？ | 1 Router-LSA（所有路由器）；2 Network-LSA（DR）；3 Network Summary-LSA（ABR）；4 ASBR-Summary-LSA（ABR）；5 AS-external-LSA（ASBR）；7 NSSA-LSA（ASBR，仅 NSSA 内）。 |  |
| C02 | 各类 LSA 的泛洪范围？ | 1、2 类只在本区域泛洪；3、4 类由 ABR 跨区域通告；5 类通告到所有区域（Stub、NSSA 除外）；7 类只在始发 NSSA 内泛洪，不能直接进入 Area 0。 |  |
| C03 | LSA 头部用什么三元组唯一标识？用什么判断新旧？ | 唯一标识：LS Type + Link State ID + Advertising Router。判断新旧：LS Sequence Number → LS Checksum → LS Age（MaxAge=3600s；Age 差不超过 15min 视为相同，保留先收到的）。 |  |
| C04 | LSA 头部有哪些主要字段？ | LS Age、Options、LS Type、Link State ID、Advertising Router、LS Sequence Number、LS Checksum、Length。 |  |
| C05 | Router-LSA（1 类）的作用和关键标志位 V/E/B 的含义？ | 每台路由器产生，描述直连接口/链路状态与开销，区域内的 LSA。V=虚连接端点；E=ASBR；B=ABR；link 数=链路数量。 |  |
| C06 | Router-LSA 中的三种 Link Type 及各自的 Link ID、Link Data 是什么？ | P2P：Link ID=邻居 Router ID，Link Data=本端接口 IP；TransNet：Link ID=DR 接口 IP，Link Data=本端接口 IP；StubNet：Link ID=网段地址，Link Data=掩码。前两类是拓扑信息，StubNet 是网段信息。 |  |
| C07 | Network-LSA（2 类）由谁产生？描述了哪些内容？Link State ID 是什么？ | 由 DR 产生；描述该 MA 网段内所有与 DR 建立邻接的路由器（含 DR 自己）以及网段掩码。Link State ID = DR 的接口 IP 地址。 |  |
| C08 | 区域内路由计算依赖哪两类 LSA？SPF 计算的两个阶段分别做什么？ | 依赖 Router-LSA 和 Network-LSA。Phase 1：以自己为根构建 SPF 树（每次选累计 Cost 最小的节点加入）；Phase 2：把网段信息作为叶子挂到对应节点，计算最优路由。 | SPF 树是单向最短路径，保证区域内路由无环。 |
| C09 | 3 类 LSA 由谁产生？关键字段含义？ | ABR 产生，用于向其他区域通告本区域的路由；Link State ID=目的网段地址，Network Mask=掩码，Metric=ABR 到该网段的开销。 | 开销相加：本路由器到 ABR 的 Cost + LSA 携带的 Metric。 |
| C10 | OSPF 区域间路由的三条防环机制是什么？ | ① 非骨干区域必须与 Area 0 相连，区域间路由经 Area 0 中转，不能在两个非骨干区域间直接传递；② ABR 不把描述某区域内网段的 3 类 LSA 再注回该区域；③ ABR 不从非骨干区域收到的 3 类 LSA 计算区域间路由。 |  |
| C11 | 虚连接（Virtual Link）的作用是什么？可以在哪些路由器上建立？ | 使骨干区域在逻辑上连续（解决非骨干区域未直连 Area 0 / 骨干区域不连续）。可在任意两个 ABR 上建立，要求这两个 ABR 都有端口连接到同一个非骨干区域；属临时手段。 |  |
| C12 | 4 类 LSA 由谁产生？作用是什么？Link State ID 是什么？ | ABR 产生；描述到 ASBR 的路由，通告给除 ASBR 所在区域外的其他相关区域。Link State ID = ASBR 的 Router ID；Network Mask 字段无意义。 |  |
| C13 | 5 类 LSA 由谁产生？泛洪范围？Link State ID 与 E 位含义？ | ASBR 产生，描述到达 OSPF 域外的路由，通告到所有区域（Stub、NSSA 除外）；Link State ID=外部目的网络地址；E 位 0=Metric-Type-1，1=Metric-Type-2。 |  |
| C14 | 外部路由 Metric-Type-1 与 Metric-Type-2 的开销计算方式和区别？ | Type 1（可信度高）：开销 = 到 ASBR 的内部开销 + 外部开销；Type 2（缺省，可信度低）：开销只算外部开销。 | 同一前缀：Type 1 优先级高于 Type 2。 |
| C15 | OSPF 同一前缀的四种路由优先级从高到低是？ | 区域内路由 > 区域间路由 > Metric-Type-1 外部路由 > Metric-Type-2 外部路由。 |  |
| C16 | 5 类 LSA 中 Forwarding Address（FA）字段的作用是什么？ | 指定到达所通告外部目的地址的报文应转发到的地址，可用于避免次优路径。FA 不一定为 0.0.0.0（课件判断题：错误）。 |  |
| C17 | 内部路由器、ABR、ASBR 的定义？ | 内部路由器：所有接口属于同一个区域；ABR：接口分别连接两个及以上不同区域；ASBR：引入了外部路由的 OSPF 设备（承担域外路由引入）。 |  |
| C18 | 路由器收到一个 LSA 后如何处理？ | 本地没有 → 加入 LSDB 并泛洪；比本地新 → 更新并泛洪；与本地相同 → 忽略并停止泛洪；LSA 损坏（如 Checksum 错误）→ 不接收。 |  |
| C19 | ABR 可能产生哪些类型的 LSA？ | Router-LSA（1 类，自身也是路由器）、Network Summary-LSA（3 类）、ASBR-Summary-LSA（4 类）；（NSSA 中做 7→5 转换时也会产生 5 类）。 |  |
| SC06_补1 | Router-LSA 的 P2P 和 TransNet 两类 Link 属于什么信息？ | P2P、TransNet 这两类是拓扑信息。 | 从 C06 补拆的单问卡 |
| SC06_补2 | Router-LSA 的 StubNet 类型 Link 属于什么信息？ | StubNet 是网段信息。 | 从 C06 补拆的单问卡 |
| SC09_补2 | 3 类 LSA 的作用是什么？ | 用于向其他区域通告本区域的路由。 | 从 C09 补拆的单问卡 |
| SC12_补2 | 4 类 LSA 的作用是什么？ | 描述到 ASBR 的路由，通告给除 ASBR 所在区域外的其他相关区域。 | 从 C12 补拆的单问卡 |
| SC12_补3 | 4 类 LSA 的 Network Mask 字段有什么含义？ | Network Mask 字段无意义。 | 从 C12 补拆的单问卡 |
| SC13_补2 | 5 类 LSA 描述的是什么路由？ | 描述到达 OSPF 域外的路由。 | 从 C13 补拆的单问卡 |

## 03 特殊区域与其他特性（26 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| D01 | OSPF 定义了哪几种特殊区域？ | Stub（末梢）、Totally Stub（完全末梢）、NSSA（非完全末梢）、Totally NSSA（完全非完全末梢）。 |  |
| D02 | Stub 区域过滤哪些 LSA？缺省路由如何产生？ | ABR 不向 Stub 区域注入 4 类和 5 类 LSA；ABR 用 3 类 LSA 下发一条缺省路由，保证区域内路由器能访问 AS 外部。 | 区域内仍有 1、2、3 类 LSA。 |
| D03 | Totally Stub 与 Stub 的区别？配置命令有何不同？ | Totally Stub 连 3 类（区域间）LSA 也过滤，只保留 ABR 下发的 3 类缺省路由；配置时在 ABR 上追加 no-summary：area x → stub no-summary。 | 区域内只保留 1、2 类和缺省 3 类；外部/其他区域变化不影响本区域重算。 |
| D04 | 配置 Stub 区域有哪些限制？ | ① 骨干区域不能配置为 Stub；② 区域内所有路由器都必须配置为 Stub；③ 不能引入也不接收 AS 外部路由；④ 虚连接不能穿越 Stub 区域。 |  |
| D05 | NSSA 区域的特点？7 类 LSA 的泛洪与转换规则？ | 可以引入外部路由（ASBR 产生 7 类 LSA），但不学习其他区域引入的外部路由；7 类只在始发 NSSA 内泛洪，不能直接进入 Area 0；NSSA 的 ABR 将 7 类转换为 5 类注入 Area 0。 |  |
| D06 | Totally NSSA 与 NSSA 的配置区别？ | ABR 上追加 no-summary：area x → nssa no-summary（同时过滤 3 类并下发 3 类缺省路由）。 |  |
| D07 | NSSA 中执行 7 类转 5 类的 ABR，其角色是什么？ | 此时它也是 ASBR（课件原文：在 NSSA 区域中，ABR 执行 7 类 LSA 转化成 5 类 LSA 动作，此时它也是 ASBR）。7→5 转换是 NSSA ABR 自动做的，没有单独开启命令；NSSA 的配置是 area x → nssa（Totally NSSA 加 no-summary），引入外部路由的命令是 import-route。 | 2026-12-22 补课件原话与命令说明 |
| D08 | 区域间路由汇总在什么设备上配置？命令是什么？ | 在 ABR 上配置，区域视图：area 1 → abr-summary 172.16.0.0 255.255.248.0。 | 明细路由翻动的影响被限制在原区域内。 |
| D09 | 外部路由汇总在什么设备上配置？命令是什么？ | 在 ASBR 上配置：asbr-summary 172.17.0.0 255.255.248.0（OSPF 进程视图）。NSSA 区域的 ASBR 也可以；做 7→5 转换的 ABR（此时也是 ASBR）同样适用。 |  |
| D10 | OSPF 报文认证有哪两种方式？同时存在时优先哪种？ | 区域认证、接口认证；两种同时存在时优先使用接口认证。 | 例：接口下 ospf authentication-mode md5 1 cipher Huawei；区域认证要求区域内所有路由器认证模式与口令一致。 |
| D11 | Silent-Interface 的作用是什么？ | 接口不接收也不发送 OSPF 报文（不建邻居），但该接口的直连路由仍可发布到 OSPF。 | 配置：ospf 进程下 silent-interface GigabitEthernet x/x/x；适用于连终端/服务器的接口。 |
| D12 | 四类区域的缺省路由分别由谁、用什么 LSA 发布？ | 普通区域：ASBR 用 default-route-advertise 发布 5 类；Stub / Totally Stub：ABR 自动用 3 类；NSSA：ASBR 用 nssa default-route-advertise 发布 7 类；Totally NSSA：ABR 自动用 3 类。 |  |
| D13 | import-route 能否引入缺省路由？要向普通 OSPF 区域通告缺省路由该怎么做？ | 不能。需在 ASBR 上配置 default-route-advertise（可带 always、cost、type 等参数）发布缺省路由。 | 缺省情况下普通区域的 OSPF 设备不产生缺省路由。 |
| D14 | 对发送的 LSA 进行过滤用什么命令？对 ABR 的 3 类 LSA 过滤呢？ | 接口出方向：ospf filter-lsa-out { all \| summary \| ase \| nssa }；ABR 区域视图：filter { acl \| ip-prefix \| route-policy } export / import，只对 Type3（Summary）LSA 生效。 |  |
| D15 | lsdb-overflow-limit 的作用？进入 Overflow 状态后如何处理？ | 限制 LSDB 中 External LSA 的最大条目数。达到上限进入 Overflow 状态并启动定时器（默认 5 秒）：删除自己产生的非缺省外部路由、不产生新的、丢弃新收到的外部 LSA 且不回复确认；超时后若仍超限则重启定时器，否则退出。 |  |
| D16 | 传输区域（Transit Area）与末端区域（Stub Area）的区别？ | 传输区域除承载本区域流量外，还承载源和目的都不属于本区域的穿越型流量（如 Area 0）；末端区域只承载本区域发起或访问本区域的流量。 |  |
| SD12_1 | 普通区域的缺省路由由谁、用什么 LSA 发布？ | 普通区域：ASBR 用 default-route-advertise 发布 5 类 LSA 通告缺省路由。 | 从 D12 拆出的单问卡 |
| SD12_2 | Stub / Totally Stub 区域的缺省路由由谁、用什么 LSA 发布？ | Stub / Totally Stub：ABR 自动用 3 类 LSA 发布缺省路由。 | 从 D12 拆出的单问卡 |
| SD12_3 | NSSA 区域的缺省路由由谁、用什么 LSA 发布？ | NSSA：ASBR 用 nssa default-route-advertise 发布 7 类 LSA 通告缺省路由。 | 从 D12 拆出的单问卡 |
| SD12_4 | Totally NSSA 区域的缺省路由由谁、用什么 LSA 发布？ | Totally NSSA：ABR 自动用 3 类 LSA 发布缺省路由。 | 从 D12 拆出的单问卡 |
| SD08_1 | 区域间路由汇总在什么设备上配置？ | 在 ABR 上配置；明细路由翻动的影响被限制在原区域内。 | 从 D08 拆出的单问卡 |
| SD08_2 | 区域间路由汇总的配置命令是什么？ | 在区域视图下配置：area 1 → abr-summary 172.16.0.0 255.255.248.0。 | 从 D08 拆出的单问卡 |
| SD13_2 | 要向普通 OSPF 区域通告缺省路由该怎么做？ | 需在 ASBR 上配置 default-route-advertise（可带 always、cost、type 等参数）发布缺省路由；缺省情况下普通区域的 OSPF 设备不产生缺省路由。 | 从 D13 拆出的单问卡 |
| SD09_1 | 外部路由汇总在什么设备上配置？ | 在 ASBR 上配置。NSSA 区域的 ASBR 也可以；做 7→5 转换的 ABR（此时也是 ASBR）同样适用。 | 从 D09 拆出的单问卡 |
| SD09_2 | 外部路由汇总用什么命令配置？ | asbr-summary 172.17.0.0 255.255.248.0（OSPF 进程视图）。 | 从 D09 拆出的单问卡 |
| SD05_补1 | NSSA 的 ABR 将 7 类 LSA 转换为 5 类后注入哪个区域？ | NSSA 的 ABR 将 7 类转换为 5 类注入 Area 0。 | 从 D05 补拆的单问卡 |

## 04 高级特性与快速收敛（21 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| E01 | OSPF 的快速收敛机制包括哪些？ | PRC（部分路由计算）、智能定时器、OSPF IP FRR、与 BFD 联动。 | 课件多选答案：PRC、智能定时器、OSPF IP FRR（LSP 快速扩散属于 IS-IS）。 |
| E02 | PRC（部分路由计算）的原理是什么？ | 不重新计算整棵 SPF 树，而是部分计算、增量计算：路由变化时只对变化的叶子（路由）重新计算，新路由直接继承 SPF 树里已算好的路径与下一跳。典型场景是新增网段——直接把网段挂到对应节点下面。 |  |
| E03 | 智能定时器的作用是什么？ | 动态调整定时器的间隔：拓扑结构变化快（连续抖动）时把间隔调慢，防止震荡、避免过度占用 CPU；变化慢（偶发一次）时用最短间隔，提高响应速度。它控制三种间隔：LSA 生成、LSA 接收、SPF 计算。 | 递增规律：第 n 次(n≥2)间隔 = hold × 2^(n-2)；达到 max 后连续 3 次按最长间隔，再回到 start。 |
| E04 | 三个智能定时器的默认参数（max / start / hold，单位毫秒）分别是？ | LSA 生成（lsa-originate-interval）：5000 / 500 / 1000；LSA 接收（lsa-arrival-interval）：1000 / 500 / 500；SPF 计算（spf-schedule-interval）：10000 / 500 / 1000。 | 默认毫秒参数属记忆细节、考频低，2026-12-22 按考纲取舍下调为 aux |
| E05 | OSPF IP FRR 的原理是什么？能把故障恢复时间降到多少？ | 基于 LFA（无环替代）算法预先计算备份路径，保存在转发表中；故障时快速切换到备份链路，恢复时间可达 50ms 以内。 | 配置：ospf 1 → frr → loop-free-alternate；接口下 ospf frr block 可禁止该接口参与 FRR 备份。 |
| E06 | LFA 链路保护与节点保护的公式分别是什么？ | 链路保护：Distance_opt(N,D) < Distance_opt(N,S) + Distance_opt(S,D)；节点保护：Distance_opt(N,D) < Distance_opt(N,E) + Distance_opt(E,D)。节点链路双保护需同时满足两个公式。 |  |
| E07 | OSPF 与 BFD 联动时，BFD 会话何时建立？ | OSPF 邻居状态到达 Full 后通知 BFD 建立会话；链路故障时 BFD 快速感知并通知 OSPF 重新计算路由。 | 命令：ospf 进程下 bfd all-interfaces enable；接口下 ospf bfd enable。 |
| E08 | OSPF GR 中的三个角色/概念是什么？GR 通过什么 LSA 通知邻居？ | GR Restarter（重启路由器）、GR Helper（协助的邻居）、GR Session（能力协商）。通过 Grace-LSA（Opaque 9 类 LSA）通告 GR 的时间、原因等。 | 需先使能 opaque-capability enable，再配置 graceful-restart。 |
| E09 | OSPF GR 的持续时间上限、缺省 period 是多少？如何触发 GR 重启？ | GR 持续时间最长不超过 1800 秒；period 缺省 120 秒。触发：reset ospf process graceful-restart；查看：display ospf graceful-restart。 |  |
| E10 | OSPF GR 成功退出与失败的判定条件（Restarter 与 Helper 各是什么）？ | Restarter：GR 超时前与重启前的所有邻居重新建立邻居关系 → 成功；超时未恢复、接口变化等 → 失败。Helper：收到 Restarter 发送的 Age 为 3600 的 Grace-LSA 且邻居为 Full → 成功。 |  |
| E11 | NSR 与 GR 的区别是什么？ | GR：依赖邻居（Helper）协助，重启期间转发不中断，恢复后重新建邻居并重建路由表；NSR：主备主控实时备份，主备倒换时控制平面与转发平面都不中断，不依赖对端设备，收敛更快。 | NSR 三阶段：批量备份 → 实时备份 → 主备倒换。 |
| E12 | 华为设备系统 HA 工作模式的缺省值是什么？如何切换为 NSR？ | 缺省为 NSF 模式。switchover mode nonstop-routing 切换为 NSR；nonstop-forwarding 为 NSF。 |  |
| E13 | OSPF 等价路由如何形成？负载分担最大数量用什么命令配置？ | 同一目的地址、同一协议、开销值相同的多条路由形成等价路由，可负载分担。命令：maximum load-balancing number（OSPF 进程视图）。 |  |
| E14 | 把缺省路由通告到普通 OSPF 区域的命令是什么？有什么注意点？ | default-route-advertise（可带 always、cost、type、route-policy 等）。import-route 不能引入外部缺省路由；且需保证静态缺省路由的优先级低于 OSPF 通告的缺省路由才能生效。 |  |
| SE14_1 | 把缺省路由通告到普通 OSPF 区域的命令是什么？ | default-route-advertise（可带 always、cost、type、route-policy 等）。 | 从 E14 拆出的单问卡 |
| SE14_2 | 能否用 import-route 引入外部缺省路由？ | 不能。import-route 不能引入外部缺省路由。 | 从 E14 拆出的单问卡 |
| SE14_3 | 用 default-route-advertise 通告缺省路由时，对静态缺省路由的优先级有什么要求？ | 需保证静态缺省路由的优先级低于 OSPF 通告的缺省路由，OSPF 通告的缺省路由才能生效。 | 从 E14 拆出的单问卡 |
| SE13_1 | OSPF 等价路由如何形成？ | 同一目的地址、同一协议、开销值相同的多条路由形成等价路由，可负载分担。 | 从 E13 拆出的单问卡 |
| SE13_2 | OSPF 负载分担最大数量用什么命令配置？ | maximum load-balancing number（OSPF 进程视图）。 | 从 E13 拆出的单问卡 |
| SE05_1 | OSPF IP FRR 的原理是什么？ | 基于 LFA 预先算好备份的下一跳邻居，保存进转发表；当本路由器到目标的链路断开时，不等重新收敛，直接用 FRR 把流量转发给这个备份下一跳邻居。 | 从 E05 拆出的单问卡 |
| SE05_2 | OSPF IP FRR 能把故障恢复时间降到多少？ | 50ms 以内。 | 单纯数字细节、考频低，2026-12-22 按考纲取舍下调为 aux |

## 05 OSPFv3（23 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| F01 | OSPFv3 与 OSPFv2 哪些机制保持一致？ | 区域划分与路由器类型、路由计算参数（优先级、度量值）、网络类型、五种报文、邻居状态机、DR/BDR 选举、LSA 泛洪机制、路由计算过程均不变。 |  |
| F02 | OSPFv3 与 OSPFv2 的主要不同点有哪些？ | OSPFv3 基于链路（而非网段）运行与拓扑计算；支持一条链路多实例；报文和 LSA 去掉 IP 地址含义并重构格式；LSA 头定义泛洪范围；新增承载 IPv6 前缀的 LSA；邻居只用 Router ID 标识。 |  |
| F03 | OSPFv3 对 Router ID 有什么要求？ | Router ID 为 32 bit，用点分十进制表示，与 IPv6 地址无关；必须保证自治系统内唯一；若未指定 Router ID，OSPFv3 进程无法运行（不自动从接口选举）。 |  |
| F04 | 什么是「OSPFv3 基于链路运行」？由此带来什么变化？ | 只要双方接口在同一链路上即可建邻居，接口不在同一网段也能建邻接（v2 必须同网段）；并且一条链路可运行多个实例（用 Instance ID 区分，缺省 0，两端需一致）。 |  |
| F05 | OSPFv3 报文源地址和路由下一跳默认用什么地址？虚连接上有什么例外？ | 使用链路本地地址（FE80::/10）；虚连接上必须使用全球单播地址或站点本地地址。 |  |
| F06 | OSPFv3 的组播地址、协议号、报文头相比 v2 有哪些变化？ | 组播 FF02::5（所有 OSPFv3 路由器）、FF02::6（DR）；Next Header=89；报文头 Version=3，新增 1 字节 Instance ID（缺省 0），移除了所有认证字段。 |  |
| F07 | OSPFv3 Hello 报文相比 v2 的字段变化？ | 去掉 Network Mask 字段；新增 4 字节 Interface ID；Options 扩展到 3 字节，新增 R 位（转发能力）和 V6 位（参与 IPv6 路由计算）。 |  |
| F08 | OSPFv3 相比 OSPFv2 新增了哪两类 LSA？作用是什么？ | Link-LSA（0x0008）：在本链路内通告接口链路本地地址、IPv6 前缀列表等；Intra-Area-Prefix-LSA（0x2009）：描述区域内 IPv6 前缀（网段信息），只在区域内传播。 |  |
| F09 | OSPFv3 的 3 类、4 类 LSA 叫什么？与 v2 的对应关系？ | 3 类叫 Inter-Area-Prefix-LSA（0x2003，对应 Network Summary-LSA）；4 类叫 Inter-Area-Router-LSA（0x2004，对应 ASBR-Summary-LSA）；5 类 AS-External-LSA 名称相同。 |  |
| F10 | OSPFv3 的 LSA 头部和 LS Type 有什么变化？ | 去掉了 Options 字段；LS Type 扩展为 2 字节（U 位：未知 LSA 处理；S2/S1：泛洪范围；Function Code 13 bit：LSA 类型）。三元组（LS Type、Link State ID、Advertising Router）仍唯一标识 LSA。 |  |
| F11 | OSPFv3 基础配置命令有哪些？ | ospfv3 1 → router-id x.x.x.x；接口下 ospfv3 1 area 1 [instance n]；查看 display ospfv3 peer / display ospfv3 lsdb / display ospfv3 routing。 |  |
| F12 | OSPFv3 如何实现认证？ | 报文头已移除认证字段，可使用 IPv6 的 IPsec 认证与安全处理，也可通过 OSPFv3 自身机制完成报文认证。 | 助记（2026-12-26）：v3 报文头删掉 v2 那套固定认证字段（AuType + Authentication）→ 默认交 IPv6 IPsec（AH/ESP）；不想用 IPsec 的环境，用 RFC 7166 的 Authentication Trailer 挂在报文尾部做可选认证。两条并行路径，不是删了又加回来。 |
| F13 | OSPFv3 的 Router-LSA 和 Network-LSA 相比 v2 有什么变化？ | 只描述拓扑，不再携带地址/掩码：Router-LSA 的链路由 Link Type、Interface ID、Neighbor Interface ID、Neighbor Router ID 描述；Network-LSA 删除 Network Mask，仅用相连路由器的 Router ID 描述网段。 |  |
| SF08_1 | OSPFv3 相比 OSPFv2 新增的 Link-LSA（0x0008）的作用是什么？ | Link-LSA（0x0008）：在本链路内通告接口链路本地地址、IPv6 前缀列表等。 | 从 F08 拆出的单问卡 |
| SF08_2 | OSPFv3 相比 OSPFv2 新增的 Intra-Area-Prefix-LSA（0x2009）的作用是什么？ | Intra-Area-Prefix-LSA（0x2009）：描述区域内 IPv6 前缀（网段信息），只在区域内传播。 | 从 F08 拆出的单问卡 |
| SF04_1 | 什么是「OSPFv3 基于链路运行」？ | 只要双方接口在同一链路上即可建邻居，接口不在同一网段也能建邻接（v2 必须同网段）。 | 从 F04 拆出的单问卡 |
| SF04_2 | OSPFv3 在一条链路上如何运行多个实例？ | 一条链路可运行多个实例，用 Instance ID 区分，缺省 0，两端需一致。 | 从 F04 拆出的单问卡 |
| SF09_1 | OSPFv3 的 3 类 LSA 叫什么？ | 3 类叫 Inter-Area-Prefix-LSA（0x2003），对应 v2 的 Network Summary-LSA。 | 从 F09 拆出的单问卡 |
| SF09_2 | OSPFv3 的 4 类 LSA 叫什么？ | 4 类叫 Inter-Area-Router-LSA（0x2004），对应 v2 的 ASBR-Summary-LSA。 | 从 F09 拆出的单问卡 |
| SF09_3 | OSPFv3 的 5 类 LSA 与 v2 的名称有什么关系？ | 5 类 AS-External-LSA 名称相同（与 v2 一致）。 | 从 F09 拆出的单问卡 |
| SF05_1 | OSPFv3 报文源地址默认使用什么地址？ | 使用链路本地地址（FE80::/10）。 | 从 F05 拆出的单问卡 |
| SF05_2 | OSPFv3 路由下一跳默认使用什么地址？ | 使用链路本地地址（FE80::/10）。 | 从 F05 拆出的单问卡 |
| SF05_3 | OSPFv3 虚连接上对地址有什么例外要求？ | 虚连接上必须使用全球单播地址或站点本地地址，不能使用链路本地地址（FE80::/10）。 | 从 F05 拆出的单问卡 |

## 06 笔记补充（45 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| N01 | OSPF Hello 报文发往哪个组播地址？TTL 是多少？会跨路由器转发吗？ | 发往 224.0.0.5，TTL=1；Hello 是链路本地、单跳报文，路由器不会把 Hello 转发到下一个网段。同一直连网段内所有运行 OSPF 的接口都能收到。 |  |
| N02 | 修改了 Router ID 或接口 DR 优先级后，怎样才能生效？ | 需要执行 reset ospf process 重置 OSPF 进程后才会重新生效/重新选举。 |  |
| N03 | OSPF 自产 LSA 的周期性刷新间隔是多少？同一个 LSA 的更新抑制间隔是多少？ | 周期性刷新默认每 1800 秒一次；同一个 LSA 通常最多每 5 秒更新一次，防止接口频繁震荡造成泛洪风暴。 |  |
| N04 | 四种 OSPF 网络类型的 Hello / Dead 定时器默认值分别是多少？ | Broadcast、P2P：10s / 40s；NBMA、P2MP：30s / 120s。 |  |
| N05 | 邻居卡在 ExStart 状态时优先检查什么？原因是什么？ | 优先检查两端 MTU 是否一致。DBD 不能靠 IP 分片兜底，MTU 不一致时大 DBD 被丢弃，主从协商无法完成。华为设备缺省不检查 MTU（DBD 中 MTU 填 0），可开启 ospf mtu-enable 提前暴露。 | 其他原因：Router ID 冲突、网络类型不匹配、ACL 拦截 DBD、DD 序列号问题。 |
| N06 | 虚链路的配置命令、所属区域和限制条件？ | 在传输区域视图下配置 vlink-peer <对端 Router ID>；虚链路永远属于 Area 0；只能穿越一个传输区域（不能穿越 Stub/NSSA）；两端必须是 ABR。查看 display ospf vlink。 | 虚链路用对端 Router ID 配置，不用接口 IP；属应急手段，设计不当可能导致环路。 |
| N07 | OSPF 认证失败时邻居通常表现为什么现象？认证有哪些类型？配置注意点？ | 邻居通常卡在 Init 或 2-Way，或收不到对方 Hello。类型：简单认证、MD5、HMAC-SHA；两端认证类型、key ID、密码必须一致；接口认证优先于区域认证；改密码后邻居会短暂断开再重建。 |  |
| N08 | DBD 交换的确认是显式还是隐式？为什么必须选主从？ | 隐式确认：Slave 回显 Master 的序列号表示收到。需要唯一序列号控制者（Master 控制递增，Slave 跟随），否则出现序列号冲突、确认歧义与同步死锁。 |  |
| N09 | OSPF 路由汇总后为什么会有一条指向 Null0 的路由？not-advertise 参数的作用？ | 汇总会自动产生一条指向 Null0 的黑洞路由用于防环；not-advertise 可使汇总路由不被通告，用于过滤。 |  |
| N10 | abr-summary 减少的是哪里的 Type 3 LSA？本区域的 Type 1/2 会减少吗？ | 减少其他区域 LSDB 中的 Type 3 数量；不减少本区域的 Type 1/2。 |  |
| N11 | OSPF 路由汇总为什么默认不开启？（说出两点以上） | 汇总会丢失明细信息，可能导致次优路由或路由黑洞；汇总开销变化可能触发短暂微环；汇总边界需要管理员按区域规划精确配置。 |  |
| N12 | OSPF 与 BFD 联动为什么不默认开启？两端是否都要配置？ | BFD 毫秒级检测可能因瞬时丢包、拥塞或调度抖动误判链路失效；会话多时增加 CPU 负担；排错更复杂。BFD 两端都要配置，否则会话无法建立；BFD 只加速故障检测，不改变状态机和 LSA 机制。 |  |
| N13 | 本应 Full 的邻居停在 2-Way，应按什么顺序排查？（至少 4 项） | 先判断是不是 DROther 之间的正常停留；若本应 Full，则查：DR 优先级是否设为 0、是否存在单向链路或 ACL 拦截、区域号/Hello-Dead 定时器/认证/掩码是否一致、Router ID 是否冲突。 |  |
| N14 | 以太网接口只连接两台路由器，会选举 DR/BDR 吗？怎样让它不选？ | 会。以太网接口缺省为 Broadcast 网络类型，即使只连两台路由器也要选举 DR/BDR；需手工配置 ospf network-type p2p 才按点对点处理（不选 DR/BDR）。 |  |
| N15 | 引入静态路由并指定外部开销类型为 Type 1 的命令是什么？ | 在 OSPF 进程视图下：import-route static type 1。 |  |
| N16 | OSPF 区域认证和接口认证分别在什么视图配置？命令是什么？ | 区域认证在 area 视图：authentication-mode md5 1 cipher 密码（对本区域所有接口生效）；接口认证在接口视图：ospf authentication-mode md5 1 cipher 密码（只对本接口生效）。 |  |
| N17 | 收到 LSA 后，按序列号怎样处理泛洪？ | 比本地新 → 安装进 LSDB 并继续泛洪；比本地旧 → 回 LSAck，但不安装、不继续泛洪；序列号相同 → 还要再比校验和（校验和大的是新的）、再比 Age，最终判定为相同的就视为重复，回 LSAck 后不再泛洪。 | 2026-12-23 与 C03/G88 的新旧判断顺序对齐 |
| N18 | 物理拔掉网线后，OSPF 要等定时器才泛洪新 LSA 吗？ | 不用。接口 up/down 是事件驱动，OSPF 立即触发新 LSA 泛洪，不等待定时器。 |  |
| SN03_1 | OSPF 自产 LSA 的周期性刷新间隔是多少？ | 周期性刷新默认每 1800 秒一次。 | 从 N03 拆出的单问卡 |
| SN03_2 | 同一个 LSA 的更新抑制间隔是多少？ | 同一个 LSA 通常最多每 5 秒更新一次，防止接口频繁震荡造成泛洪风暴。 | 从 N03 拆出的单问卡 |
| SN08_1 | DBD 交换的确认是显式还是隐式？ | 隐式确认：Slave 回显 Master 的序列号表示收到。 | 从 N08 拆出的单问卡 |
| SN08_2 | DBD 交换为什么必须选主从？ | 需要唯一序列号控制者（Master 控制递增，Slave 跟随），否则出现序列号冲突、确认歧义与同步死锁。 | 从 N08 拆出的单问卡 |
| SN14_1 | 以太网接口只连接两台路由器时会选举 DR/BDR 吗？ | 会。以太网接口缺省为 Broadcast 网络类型，即使只连两台路由器也要选举 DR/BDR。 | 从 N14 拆出的单问卡 |
| SN14_2 | 怎样让只连接两台路由器的以太网接口不选举 DR/BDR？ | 需手工配置 ospf network-type p2p，才按点对点处理（不选 DR/BDR）。 | 从 N14 拆出的单问卡 |
| SN04_1 | Broadcast 网络的 Hello / Dead 定时器默认值是多少？ | Broadcast：Hello 10s / Dead 40s。 | 从 N04 拆出的单问卡 |
| SN04_2 | P2P 网络的 Hello / Dead 定时器默认值是多少？ | P2P：Hello 10s / Dead 40s。 | 从 N04 拆出的单问卡 |
| SN04_3 | NBMA 网络的 Hello / Dead 定时器默认值是多少？ | NBMA：Hello 30s / Dead 120s。 | 从 N04 拆出的单问卡 |
| SN04_4 | P2MP 网络的 Hello / Dead 定时器默认值是多少？ | P2MP：Hello 30s / Dead 120s。 | 从 N04 拆出的单问卡 |
| SN09_1 | OSPF 路由汇总后为什么会产生一条指向 Null0 的路由？ | 汇总会自动产生一条指向 Null0 的黑洞路由，用于防环。 | 从 N09 拆出的单问卡 |
| SN09_2 | not-advertise 参数的作用是什么？ | not-advertise 可使汇总路由不被通告，用于过滤。 | 从 N09 拆出的单问卡 |
| SN16_1 | OSPF 区域认证在什么视图配置？ | 区域认证在 area 视图配置。 | 从 N16 拆出的单问卡 |
| SN16_2 | OSPF 区域认证的配置命令是什么？ | authentication-mode md5 1 cipher 密码。 | 从 N16 拆出的单问卡 |
| SN16_3 | OSPF 区域认证的生效范围是什么？ | 对本区域所有接口生效。 | 从 N16 拆出的单问卡 |
| SN16_4 | OSPF 接口认证在什么视图配置？ | 接口认证在接口视图配置。 | 从 N16 拆出的单问卡 |
| SN16_5 | OSPF 接口认证的配置命令是什么？ | ospf authentication-mode md5 1 cipher 密码。 | 从 N16 拆出的单问卡 |
| SN16_6 | OSPF 接口认证的生效范围是什么？ | 只对本接口生效。 | 从 N16 拆出的单问卡 |
| SN01_1 | OSPF Hello 报文发往哪个组播地址？ | 发往 224.0.0.5；同一直连网段内所有运行 OSPF 的接口都能收到。 | 从 N01 拆出的单问卡 |
| SN01_2 | OSPF Hello 报文的 TTL 是多少？ | TTL=1。 | 从 N01 拆出的单问卡 |
| SN01_3 | OSPF Hello 报文会跨路由器转发吗？ | 不会。Hello 是链路本地、单跳报文，路由器不会把 Hello 转发到下一个网段。 | 从 N01 拆出的单问卡 |
| SN05_1 | 邻居卡在 ExStart 状态时优先检查什么？ | 优先检查两端 MTU 是否一致。 | 从 N05 拆出的单问卡 |
| SN05_2 | 为什么两端 MTU 不一致会导致邻居卡在 ExStart 状态？ | DBD 不能靠 IP 分片兜底，MTU 不一致时大 DBD 被丢弃，主从协商无法完成。 | 从 N05 拆出的单问卡 |
| SN05_3 | 华为设备缺省是否检查 DBD 报文中的 MTU？ | 缺省不检查 MTU（DBD 中 MTU 填 0）。 | 从 N05 拆出的单问卡 |
| SN05_4 | 华为设备如何提前暴露 MTU 不一致的问题？ | 可开启 ospf mtu-enable 提前暴露。 | 从 N05 拆出的单问卡 |
| SN10_1 | abr-summary 减少的是哪里的 Type 3 LSA？ | 减少其他区域 LSDB 中的 Type 3 数量。 | 从 N10 拆出的单问卡 |
| SN10_2 | abr-summary 会减少本区域的 Type 1/2 LSA 吗？ | 不减少本区域的 Type 1/2。 | 从 N10 拆出的单问卡 |

## 07 细颗粒·易错点（317 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| G01 | OSPF 五种报文中，用于确认 LSA 的是哪一种？作用是什么？ | LSAck（Link State Acknowledgment，链路状态确认报文），用于确认收到的 LSA。 | 2026-12-21 由 B03 漏答拆分 |
| G02 | 主从协商发生在哪个状态？用什么报文完成？谁成为 Master？ | ExStart 状态，双方发送空的 DD 报文协商；Router ID 大的一方成为 Master。 | 易混：Hello 报文不负责主从协商 |
| G03 | Hello 报文的三项主要作用是什么？ | 邻居发现、邻居建立（参数协商）、邻居保持（周期发送以检测邻居状态）。 | DR/BDR 选举由 Hello 中的优先级和 Router ID 决定，但主从协商不是 Hello 的职责 |
| G04 | DD 报文交换的内容是什么？ | LSDB 摘要，即 LSA 头部信息（LS Type、Link State ID、Advertising Router、LS Sequence Number、LS Checksum），不是完整 LSA。 | 易混：完整 LSA 装在 LSU 中 |
| G05 | 完整 LSA 由哪个报文承载？由谁在什么状态请求？ | 由 LSU 承载完整 LSA；由 LSR 在 Loading 状态请求缺失或过期的 LSA。 |  |
| G06 | 广播网段中 DRother 与 DRother 之间会进入 ExStart / Exchange / Loading 吗？ | 不会。DRother 之间停在 2-Way，只建邻居不建邻接；只有 DR 与 BDR、DR 与 DRother、BDR 与 DRother 之间才是 Full 邻接。 | 易错：不是所有邻居都协商主从 |
| G07 | Full 状态的确切含义是什么？ | 这一对邻居的 LSDB 同步完成。不等于全网 LSDB 一致，也不等于路由表相同。 | Full 是针对某一对邻居的状态 |
| G08 | Type 1（Router-LSA）的泛洪范围是哪里？ | 本区域（区域内泛洪），不是只在邻居之间。 | 2026-12-21 由 B03 顺带答错拆分 |
| G09 | Type 2（Network-LSA）的泛洪范围及描述对象？ | 在本区域内泛洪；由 DR 产生，描述该 MA/广播网段内与 DR 建邻接的路由器及网段掩码。 |  |
| G10 | Type 3（Network Summary-LSA）由谁产生？在什么范围传播？ | 由 ABR 产生，在区域之间传播，用于向一个区域通告另一个区域的路由/网段前缀。 |  |
| G11 | NBMA 的全称和含义是什么？典型链路是什么？ | Non-Broadcast Multi-Access，非广播多路访问；多路访问但不支持广播，典型链路是帧中继。 | 2026-12-21 由 B11 遗忘拆分 |
| G12 | OSPF 的 NBMA 网络是否选举 DR/BDR？Hello/Dead 默认值是多少？ | 选举 DR/BDR；Hello 30s、Dead 120s。邻接关系规则与 Broadcast 相同。 | NBMA 需手工指定（不是接口缺省类型） |
| G13 | 广播网段中 DRother 与 DRother 之间停在哪个状态？不是哪个状态？ | 停在 2-Way（不是 Init）。只建邻居不建邻接，以减少邻接数量和重复泛洪。 | 2026-12-21 由 B11 误答「初始阶段」拆分 |
| G14 | 广播网段中需要到达 Full 的邻居对有哪些？DRother 之间呢？ | DR–BDR、DR–每个 DRother、BDR–每个 DRother；DRother 之间不建邻接、不两两建邻接。 | 2026-12-21 由 B11「其他路由器两两建邻接」拆分 |
| G15 | P2P / P2MP 网络是否选举 DR/BDR？邻居之间是什么关系？ | 不选举 DR/BDR；邻居之间都建立邻接关系（Full）。 |  |
| G16 | LSA 是 OSPF 的一种报文类型吗？LSA 和 LSU 是什么关系？ | 不是。OSPF 只有 Hello、DD、LSR、LSU、LSAck 五种报文；LSA（链路状态通告）是数据条目，装在 LSU 报文中传播，一个 LSU 可携带一个或多个 LSA。 | 2026-12-21 由 B03 把 LSA 当成报文拆分 |
| G17 | LSA 描述的是什么信息？ | LSA 描述链路状态，例如路由器接口的开销、连接对象等；LSA 是 OSPF 进行路由计算的关键依据，保存在 LSDB 中。 | 不是「描述路由信息」 |
| G18 | DR/BDR 选举是抢占式的吗？新加入的高优先级路由器会怎样？ | 非抢占式。新加入的设备不能直接成为 DR/BDR，会作为 DRother；只有当前 DR/BDR 失效时才重新选举。 | 2026-12-21 由 B13 漏答拆分 |
| G19 | 接口的 DR 优先级默认是多少？设为 0 表示什么？ | 默认是 1；设为 0 表示该接口不参与 DR/BDR 选举，只能成为 DRother。 | 2026-12-21 由 B13 漏答拆分 |
| G20 | DR/BDR 选举是基于设备还是基于接口？同一台路由器在不同网段的角色一样吗？ | 基于接口（每个广播/NBMA 网段独立选举）；同一台路由器在不同网段可以是不同角色。 | 2026-12-21 由 B13 漏答拆分 |
| G21 | OSPF 的参考带宽（reference bandwidth）默认是多少？修改它的命令和注意点？ | 默认 100 Mbit/s；在 OSPF 进程视图用 bandwidth-reference 修改，所有路由器的参考带宽必须一致。 | 2026-12-21 由 B16 漏答拆分 |
| G22 | 什么是「累计 Cost」？ | 流量从源网段到目的网段所经过的所有路由器的出接口 Cost 之和。 | 2026-12-21 由 B16 漏答拆分 |
| G23 | 接口 Cost 的计算公式是什么？结果怎么取整？ | 接口 Cost ＝ 参考带宽 ÷ 接口带宽；结果取整且最小为 1。 | 分子是「参考带宽」，不是「目标速率」 |
| G24 | 默认参考带宽 100 Mbit/s 下，百兆接口和千兆接口的 Cost 分别是多少？ | 都是 1。100/100＝1；100/1000＝0.1 取整后为 1。 | 所以 GE 接口默认 Cost 也是 1 |
| G25 | 手工配置了 router-id 后，还会再去看 Loopback 或物理接口的 IP 吗？ | 不会。手工配置优先级最高，配置了就用手工值。 | 2026-12-21 由 B15 未答出拆分 |
| G26 | 没有手工配置 Router ID 时，路由器如何确定自己的 Router ID？ | 取 Loopback 接口中最大的 IP 地址作为 Router ID。 | 2026-12-21 由 B15 未答出拆分 |
| G27 | 既没手工配置 Router ID、也没有 Loopback 接口时，Router ID 怎么来？ | 取物理接口中最大的 IP 地址作为 Router ID。 |  |
| G28 | 「Router ID 大者优先」用在哪两个场景？（与 Router ID 怎么选是两码事） | ① DD 主从协商：Router ID 大的一方成为 Master；② DR/BDR 选举：接口优先级相同时 Router ID 大者优先。 | 易混：「选举规则」问的是 Router ID 从哪来，不是它选上后有什么作用 |
| G29 | 累计 Cost 中，沿途每台路由器计入的是出接口还是入接口的 Cost？ | 出接口。累计 Cost ＝ 沿途所有路由器的出接口 Cost 之和。 | 2026-12-21 由 B16「所有接口相加」拆分 |
| G30 | 未手工配置 Router ID 时，从多个 Loopback（或多个物理接口）IP 中选哪一个？ | 选其中最大的 IP。顺序是：先看 Loopback 接口取最大；没有 Loopback 再看物理接口取最大。 | 2026-12-21 由 B15 漏掉「最大」拆分 |
| G31 | Broadcast、P2P 接口的 HelloInterval 默认是多少秒？ | 10 秒。 | 2026-12-21 由 B04 忘记拆分 |
| G32 | RouterDeadInterval 默认是多少秒？和 Hello 间隔是什么关系？ | 40 秒；等于 Hello 间隔的 4 倍（同一接口上邻居失效时间＝4×Hello）。 | 2026-12-21 由 B04 忘记拆分 |
| G33 | NBMA、P2MP 接口的 Hello / Dead 默认值是多少？ | Hello 30 秒，Dead 120 秒。 | Broadcast、P2P 是 10 / 40 |
| G34 | OSPF 的四种网络类型是哪四种？（别和区域类型搞混） | Broadcast（广播）、P2P（点到点）、NBMA（非广播多路访问）、P2MP（点到多点）。 | 2026-12-21 由 B14 答成区域类型（骨干/非骨干/Stub/NSSA）拆分 |
| G35 | 四种网络类型中，哪些选举 DR/BDR？哪些不选？ | Broadcast、NBMA 选举 DR/BDR；P2P、P2MP 不选举。 | 2026-12-21 由 B14 拆分 |
| G36 | 接口缺省网络类型：以太网接口是什么？串口（PPP/HDLC）是什么？P2MP 呢？ | 以太网接口缺省 Broadcast；串口（封装 PPP/HDLC）缺省 P2P；P2MP 需手工指定。 | 2026-12-21 由 B14 拆分 |
| G37 | Stub、Totally Stub、NSSA、Totally NSSA 属于网络类型还是区域类型？ | 属于 OSPF 的特殊区域类型（按区域允许/过滤哪些 LSA 来划分），不是网络类型。 | 网络类型看接口链路；区域类型看逻辑分区与 LSA 过滤 |
| G38 | OSPF 按工作机制属于哪一类路由协议？ | 链路状态路由协议（Link-State），不是距离矢量路由协议，也不是生成树协议。 | 2026-12-21 由 B01 答成「最小生成树算法」拆分 |
| G39 | OSPF 用什么算法计算路由？每台路由器以什么为树根？ | SPF（Shortest Path First，最短路径优先）算法；每台路由器以自己为根，生成一棵无环的最短路径树。 | 不是「最小生成树」 |
| G40 | SPF 树和最小生成树（STP 的生成树）是一回事吗？ | 不是。SPF 是单源最短路径树，保证从本路由器到每个节点路径开销最小；最小生成树让全树边的总开销最小，用于二层防环，不用于 OSPF 选路。 |  |
| G41 | MA 网络上 n 台路由器若不选 DR，会形成多少个邻接关系？ | n(n-1)/2 个（例如 5 台就是 10 个）。邻接数量多、管理复杂，还会造成重复的 LSA 泛洪。 | 2026-12-21 由 B12 漏答拆分 |
| G42 | BDR 的作用是什么？ | BDR 是 DR 的备份；DR 失效时 BDR 快速接管 DR 的工作，避免单点故障。 | 2026-12-21 由 B12 漏答拆分 |
| G43 | 由 DR 代表 MA 网段产生的 LSA 是哪一类？描述什么？ | Type 2 Network-LSA，描述该网段内所有与 DR 建邻接的路由器（含 DR 自己）及网段掩码。 | 2026-12-21 由 B12 漏答拆分 |
| G44 | RouterDeadInterval 与 HelloInterval 的倍数关系是什么？改了 Hello 之后 Dead 怎么变？ | RouterDeadInterval ＝ 4 × HelloInterval；在同一接口上把 Hello 间隔改了，Dead 会自动变成其 4 倍。 | 2026-12-21 由 B04 漏答「关系」拆分 |
| G45 | OSPF 接口的缺省网络类型是怎么确定的？能不能改？ | 按物理接口与数据链路层封装自动确定：以太网接口缺省 Broadcast，串口（PPP/HDLC）缺省 P2P，P2MP 无缺省需手工指定；可用接口命令 ospf network-type 手工修改，邻居两端必须一致。 | 2026-12-21 由 B14 漏答拆分 |
| G46 | OSPF 里说的「串口」指哪类接口？是 Console 调试口吗？ | 指 WAN 串行接口 Serial（通常封装 PPP 或 HDLC，如 V.35 那种老式广域网接口）；不是 Console 调试口，Console 口不跑 OSPF。 | 2026-12-21 由 G36 答成 Console 口拆分 |
| G47 | 以太网接口的 OSPF 缺省网络类型是什么？ | Broadcast（广播）。即使只接两台路由器也按 Broadcast 处理、要选 DR/BDR。 |  |
| G48 | 串口（封装 PPP/HDLC）的 OSPF 缺省网络类型是什么？ | P2P（点到点），不选举 DR/BDR。 |  |
| G49 | P2MP 是多路访问吗？它支持广播/组播吗？OSPF 怎么处理它？ | P2MP 是一台对多台的连接（一种多路访问形态），但不支持广播/组播；OSPF 因此不选 DR/BDR、邻居之间都建邻接，且网络类型需手工指定。 | 2026-12-21 由 G36 误解 P2MP 拆分 |
| G50 | 点对点（P2P）和点到多点（P2MP）的区别是什么？ | P2P 只有两个端点、一对一的链路；P2MP 是一个端点对多个端点、一对多的链路（无广播）。两者都不选 DR/BDR。 |  |
| G51 | OSPF 报文封装在 TCP、UDP 还是 IP 之上？ | 直接封装在 IP 之上，不使用 TCP/UDP。（对比：BGP 使用 TCP 179。） | 2026-12-21 由 B02 答成「封装在链路状态协议中」拆分 |
| G52 | OSPF 的 IP 头部协议号（Protocol/Next Header）是多少？ | 89。 | 常见协议号：ICMP 1、TCP 6、UDP 17、OSPF 89、VRRP 112 |
| G53 | 查看 OSPF 邻居状态（邻居表）的命令是什么？ | display ospf peer。 | 2026-12-21 由 B17 未答出拆分 |
| G54 | 查看 OSPF 链路状态数据库（LSDB）的命令是什么？ | display ospf lsdb；可按类型查看，如 display ospf lsdb router / network / summary / asbr / external / nssa。 |  |
| G55 | 查看 OSPF 路由表的命令是什么？和全局路由表命令有什么区别？ | display ospf routing；全局路由表用 display ip routing-table。两者是两张不同的表。 |  |
| G56 | 查看 OSPF 接口信息（网络类型、Cost、DR/BDR）的命令是什么？ | display ospf interface。 |  |
| G57 | 什么是组播地址？IPv4 组播地址的范围是多少？ | 组播地址代表「一组接收者」，发往该地址的报文只有加入该组的设备才接收处理；IPv4 组播地址范围是 224.0.0.0–239.255.255.255。 | 2026-12-21 由 B21 前置概念缺失补充 |
| G58 | 单播、广播、组播的区别是什么？ | 单播＝一对一（一台设备）；广播＝一对所有（同一网段全部设备）；组播＝一对多（一组接收者）。 | 2026-12-21 由 B21 前置概念缺失补充 |
| G59 | 224.0.0.5 是什么地址？谁监听？ | 224.0.0.5（AllSPFRouters），所有运行 OSPF 的路由器都监听；Hello 报文发往该地址。 |  |
| G60 | 224.0.0.6 是什么地址？谁监听？ | 224.0.0.6（AllDRouters），只有 DR/BDR 监听；DRother 向 DR/BDR 发送更新时使用。 |  |
| G61 | 224.0.0.x 这类组播地址能跨网段转发吗？ | 不能。224.0.0.x 是本地链路范围的组播地址（TTL=1），只在本地链路内有效，不跨路由器转发。 |  |
| G62 | 监听 224.0.0.6 的只是 DR 吗？还有谁？ | DR 和 BDR 都监听 224.0.0.6（AllDRouters），不是只有 DR。 | 2026-12-21 由 B21 漏掉 BDR 拆分 |
| G63 | 两个 OSPF 组播地址的英文名称分别是什么？ | 224.0.0.5＝AllSPFRouters；224.0.0.6＝AllDRouters。 |  |
| G64 | OSPF 里「使能接口」是什么意思？被使能的接口才做什么？ | 让接口参与 OSPF（被划入某个区域）。被使能的接口才会收发 OSPF 报文、建邻居、把直连网段宣告进 OSPF；没使能的接口不参与 OSPF。 | 2026-12-21 由 B18 前置概念缺失补充 |
| G65 | 用 network 命令使能接口：在哪个视图、什么格式、匹配什么接口？ | 在 OSPF 区域视图下：area 0 → network 10.0.12.0 0.0.0.255（网段＋反掩码）；IP 落在该网段内的接口被使能进这个区域。 | 2026-12-21 由 B18 未答出拆分 |
| G66 | 用接口命令使能 OSPF：在哪个视图、命令是什么？ | 在接口视图下：ospf enable 1 area 0（进程号 area 区域号）。 | 2026-12-21 由 B18 未答出拆分 |
| G67 | 同一个接口同时配了 network 和 ospf enable，哪个生效？ | ospf enable 优先（优先级高于 network）。 | 2026-12-21 由 B18 未答出拆分 |
| G68 | 1 类 LSA 叫什么？由谁产生？ | Router-LSA（路由器 LSA），每台 OSPF 路由器都会产生（不是 DR 产生），描述本路由器的直连接口/链路状态与开销。 | 2026-12-21 由 C01 误答「1、2 类都由 DR 产生」拆分 |
| G69 | 2 类 LSA 叫什么？由谁产生？ | Network-LSA（网络 LSA），由 DR 产生，描述该 MA 网段内与 DR 建邻接的路由器及网段掩码。 |  |
| G70 | 3 类 LSA 叫什么？由谁产生？ | Network Summary-LSA（网络汇总 LSA），由 ABR 产生。 |  |
| G71 | 4 类 LSA 叫什么？由谁产生？ | ASBR-Summary-LSA（ASBR 汇总 LSA），由 ABR 产生。 |  |
| G72 | 5 类 LSA 叫什么？由谁产生？ | AS-external-LSA（AS 外部 LSA），由 ASBR 产生。 |  |
| G73 | 7 类 LSA 叫什么？由谁产生？ | NSSA-LSA（NSSA 外部 LSA），由 NSSA 区域内的 ASBR 产生。 |  |
| G74 | Network-LSA 是第几类 LSA？由谁产生？ | 2 类 LSA，由 DR 产生，描述该 MA 网段内与 DR 建邻接的路由器及网段掩码。 | 2026-12-21 由 G69 忘记名称反向补卡 |
| G75 | ASBR-Summary-LSA 是第几类 LSA？由谁产生？ | 4 类 LSA，由 ABR 产生，用于描述到 ASBR 的路由（Link State ID 是 ASBR 的 Router ID）。 | 2026-12-21 由 G71 忘记名称反向补卡 |
| G76 | AS-external-LSA 是第几类 LSA？由谁产生？ | 5 类 LSA，由 ASBR 产生，描述到达 OSPF 域外的路由，通告到所有区域（Stub、NSSA 除外）。 | 2026-12-21 由 G72 忘记名称反向补卡 |
| G77 | NSSA-LSA 是第几类 LSA？由谁产生？在哪里泛洪？ | 7 类 LSA，由 NSSA 区域内的 ASBR 产生，只在始发 NSSA 内泛洪；出 NSSA 时由 ABR 转成 5 类。 | 2026-12-21 由 G73 忘记名称反向补卡 |
| G78 | 5 类 AS-external-LSA 的泛洪范围是什么？哪些区域收不到？ | 通告到所有区域（整个 OSPF 域），但 Stub 区域和 NSSA 区域除外。 | 2026-12-21 由 C02 答成「区域之间」拆分 |
| G79 | 7 类 LSA 的准确名称和泛洪范围？它不能直接进入哪里？ | 名称是 NSSA-LSA（不叫 NSSA Summary）；只在始发的 NSSA 区域内泛洪，不能直接进入 Area 0；出 NSSA 时由 ABR 转换成 5 类。 | 2026-12-21 由 C02 答成「区域之间」拆分 |
| G80 | 4 类 ASBR-Summary-LSA 的通告范围是什么？ | 由 ABR 通告给除 ASBR 所在区域之外的其他相关区域（跨区域）。 |  |
| G81 | BDR 会产生 2 类 Network-LSA 吗？ | 不会。2 类 Network-LSA 只由 DR 产生；BDR 是备份，只有 DR 失效、BDR 成为 DR 后才由它产生。 | 2026-12-21 由 G69 答成「DR 和 BDR 产生」拆分 |
| G82 | 4 类 LSA 的完整英文名叫什么？（注意不要漏词） | ASBR-Summary-LSA（ASBR 汇总 LSA）；名字里必须带 Summary，由 ABR 产生。 | 2026-12-21 由 G71 答成「ASBR LSA」拆分 |
| G83 | DD 报文的 I（Init）位什么时候置 1？ | 这是连续多个 DD 报文的第一个时置 1，其余为 0。 | 2026-12-21 由 B09 不知道后拆分 |
| G84 | DD 报文的 M（More）位什么时候是 1、什么时候是 0？ | 后面还有 DD 报文时 M=1；最后一个 DD 报文 M=0。 | 2026-12-21 由 B09 不知道后拆分 |
| G85 | DD 报文的 MS 位是什么含义？谁当 Master？ | MS=1 表示发送方是 Master，MS=0 表示 Slave；Router ID 大的一方成为 Master，由 Master 控制 DD 序列号。 | 2026-12-21 由 B09 不知道后拆分 |
| G86 | 唯一标识一个 LSA 的三元组是哪三个字段？ | LS Type（链路状态类型）＋ Link State ID（链路状态 ID）＋ Advertising Router（通告路由器，即产生该 LSA 的路由器的 Router ID）。 | 2026-12-21 由 C03 不知道拆分 |
| G87 | 判断两个 LSA 谁更新，先比较什么？相同再比什么？ | 先比 LS Sequence Number（序列号大者新）；相同再比 LS Checksum（大者新）；还相同再比 LS Age。 | 2026-12-21 由 C03 不知道拆分 |
| G88 | 序列号、校验和都相同的两个 LSA 实例，怎么判断谁是新的？ | 比 LS Age：Age 差超过 15 分钟时，Age 小的更新；不超过 15 分钟则视为相同，保留先收到的那个。 | 2026-12-21 由 C03 不知道拆分 |
| G89 | LSA 头中 LS Age 的最大值（MaxAge）是多少？ | 3600 秒。 |  |
| G90 | Router-LSA（1 类）描述的是什么信息？在哪里泛洪？ | 每台路由器都会产生，描述该路由器直连接口/链路状态和开销（如接口 Cost、邻居），只在所属区域内泛洪。 | 2026-12-21 由 C05 答成「维护已知 OSPF 路由」拆分 |
| G91 | Router-LSA 中的 V 位什么时候置 1？ | 产生此 LSA 的路由器是虚连接（Virtual Link）的端点时置 1。 | 2026-12-21 由 C05 不知道 V/E/B 拆分 |
| G92 | Router-LSA 中的 E 位什么时候置 1？ | 产生此 LSA 的路由器是 ASBR 时置 1（E＝External）。 |  |
| G93 | Router-LSA 中的 B 位什么时候置 1？ | 产生此 LSA 的路由器是 ABR 时置 1（B＝Border）。 |  |
| G94 | 什么是虚连接（Virtual Link）？它属于哪个区域？ | 在传输区域（Transit Area）内、由两台 ABR 之间建立的一条逻辑点到点链路，用来让骨干区域在逻辑上连续；虚连接永远属于 Area 0，只能穿越一个传输区域（不能穿越 Stub/NSSA），两端必须是 ABR。 | 2026-12-21 由 G91「虚连接端点」前置概念补充 |
| G95 | Router-LSA 中的三种 Link Type 分别是什么？ | Point-to-Point（P2P）、TransNet、StubNet。 | 2026-12-21 由 C06 不知道拆分 |
| G96 | P2P（Point-to-Point）类型 Link 的 Link ID 和 Link Data 分别是什么？ | Link ID＝邻居路由器的 Router ID；Link Data＝宣告该 LSA 的路由器本端接口的 IP 地址。 |  |
| G97 | TransNet 类型 Link 的 Link ID 和 Link Data 分别是什么？ | Link ID＝DR 的接口 IP 地址；Link Data＝本端接口的 IP 地址。 |  |
| G98 | StubNet 类型 Link 的 Link ID 和 Link Data 分别是什么？ | Link ID＝该网段的网络地址；Link Data＝该网段的掩码。 |  |
| G99 | 什么是末梢网段（StubNet）？用家里的路由器怎么理解？它和 TransNet 的区别是什么？ | 末梢网段是只挂在本路由器接口上、下面没有其他 OSPF 路由器的网段（如 Loopback、只接手机/电脑的家中网段、只接服务器的 LAN 口）。判断只看「这个网段上还有没有别的 OSPF 路由器」：手机、电脑跑不了 OSPF，接多少台都仍是末梢网段；如果有另一台开了 OSPF 的路由器也接在同一网段，那就是 TransNet。末梢网段属于网段信息，在 SPF 树里是叶子；与「Stub 区域」（区域类型）无关。 | 2026-12-21 用户反馈“家里路由器接手机电脑”的类比易懂，已写入卡片 |
| G100 | Network-LSA（2 类）具体描述哪些内容？ | 描述该 MA 网段内所有与 DR 建立邻接关系的路由器（Attached Router，含 DR 自己），以及该网段的网络掩码。 | 2026-12-21 由 C07 答成「网段内所有路由器」拆分 |
| G102 | Network-LSA 里是否携带网段掩码？ | 携带，字段名 Network Mask，内容是 MA 网络的子网掩码。 |  |
| G103 | Link State ID 是什么？它在 1/2/3/4/5 类 LSA 中分别指什么？ | Link State ID 是 LSA 头部字段，和 LS Type、Advertising Router 一起标识一个 LSA，表示「这条 LSA 说的是谁」。1 类＝产生者的 Router ID；2 类＝DR 的接口 IP；3 类＝目的网段地址；4 类＝ASBR 的 Router ID；5 类＝外部目的网段地址。 | 2026-12-21 由 G101 前置概念补充 |
| G104 | 什么是区域内路由？它依赖哪两类 LSA？ | 目的地就在本区域内的路由（Intra-Area），由 Router-LSA（1 类）和 Network-LSA（2 类）经 SPF 算出；3 类 Network Summary 是区域间路由，不是区域内路由。 | 2026-12-21 由 C08 混淆「区域内路由 / Network Summary」拆分 |
| G105 | SPF 计算的 Phase 1 做什么？ | 构建 SPF 树：以本路由器为根，根据 Router-LSA 和 Network-LSA 的拓扑信息，每次把累计 Cost 最小的节点加入树，直到所有节点入树。 | 2026-12-21 由 C08 不知道拆分 |
| G106 | SPF 计算的 Phase 2 做什么？ | 计算最优路由：把 Router-LSA、Network-LSA 中的网段信息作为叶子挂到对应节点上，按节点加入树的顺序计算，已出现过的路由忽略。 | 2026-12-21 由 C08 不知道拆分 |
| G107 | SPF 生成的树有什么特点？（谁为根、到各节点路径、有没有环） | 是以本路由器为根的单源最短路径树（Shortest Path Tree）：从根到树中每个节点的路径开销都是最小；树中路径是单向的，保证区域内路由无环。它不叫「最小生成树」。 | 2026-12-21 用户确认 SPF 理解后固化 |
| G108 | SPF Phase 2 中，到一个叶子网段的 Cost 是怎么算出来的？ | 到该网段所属路由器节点的累计 Cost，再加上该节点连向这个网段的出接口 Cost。例：到 R4 的累计 Cost 是 4，R4 的 10.0.34.0/24 StubNet 接口 Cost 是 1，则到 10.0.34.0/24 的 Cost＝5。 | 2026-12-21 用户追问 Phase 2 后拆分 |
| G109 | OSPF 的区域内路由、区域间路由、外部路由分别由哪类 LSA 算出来？ | 区域内路由：本区域的 1 类 Router-LSA ＋ 2 类 Network-LSA（SPF）；区域间路由：ABR 产生的 3 类 Network Summary-LSA；外部路由：ASBR 产生的 5 类 AS-external-LSA，或 NSSA 内的 7 类 NSSA-LSA。 | 2026-12-21 补足「区域内路由」概念后新增 |
| G110 | 「区域内路由」和 SPF 是什么关系？区域间、外部路由也用 SPF 算吗？ | 区域内路由就是 SPF 依据本区域 1、2 类 LSA 算出来的那部分路由（「区域内」是结果的分类名，SPF 是计算方法，不是两种算法）。区域间路由靠 ABR 的 3 类 LSA 带过来的开销相加；外部路由靠 5/7 类 LSA，都不用 SPF 树。 | 2026-12-21 用户追问「区域内路由与 SPF 关系」后新增 |
| G111 | ABR 的接口分属多个区域，它怎么产生 Router-LSA？本区域 SPF 树上的网段会不会属于别的区域？ | ABR 会为每个所属区域各产生一份 Router-LSA，每份只描述该区域内的接口。1、2 类 LSA 只在区域内泛洪，所以本区域 SPF 树上的节点和网段都属于本区域，不会出现其他区域的网段。 | 2026-12-22 用户追问「Phase 2 网段是否可能跨区域」后新增 |
| G112 | 3 类 LSA 的 Link State ID 是什么？ | 路由的目的网段地址。 | 2026-12-22 由 C09 不知道拆分 |
| G113 | 3 类 LSA 的 Network Mask 字段表示什么？ | 目的网段的网络掩码。 | 2026-12-22 由 C09 不知道拆分 |
| G114 | 3 类 LSA 的 Metric 表示什么？ | ABR 到该目的网段的开销（ABR 自己算出的花费）。 | 2026-12-22 由 C09 不知道拆分 |
| G115 | 路由器收到 3 类 LSA 后，怎么算出自己到该网段的 Cost？ | 本路由器到该 ABR 的 Cost ＋ 3 类 LSA 携带的 Metric。 |  |
| G116 | 3 类 LSA 的 Metric（ABR 到目的网段的开销）是 ABR 怎么得到的？其他区域的路由器怎么用它算 Cost？ | ABR 自己就连着源区域，它用源区域的 1、2 类 LSA 跑 SPF，算出自己到该网段的 Cost，把这个值填进 3 类 LSA 的 Metric；其他区域的路由器用「自己到 ABR 的 Cost + 这个 Metric」算出自己到该网段的 Cost。 | 2026-12-22 按用户自己的理解表述 |
| G117 | 区域间路由防环机制第 1 条是什么？ | 非骨干区域必须与 Area 0 相连，区域间路由必须经 Area 0 中转；区域间路由不能直接在两个非骨干区域之间传递。 | 2026-12-22 由 C10 答成「Dijkstra 防环」拆分 |
| G118 | 区域间路由防环机制第 2 条是什么？ | ABR 不会把描述某个区域内网段的 3 类 LSA 再注回该区域。 |  |
| G119 | 区域间路由防环机制第 3 条是什么？ | ABR 不从非骨干区域收到的 3 类 LSA 计算区域间路由（不采用）。 |  |
| G120 | 为什么区域内路由不需要额外防环机制，而区域间路由要三条规则防环？ | 区域内用 SPF（最短路径树）计算，树本身单向无环；区域间是 3 类 LSA 逐区域传递，类似距离矢量，所以需要三条规则防环。 |  |
| G121 | OSPF 的骨干区域有几个？是哪一个？被切开时怎么办？ | 骨干区域只有一个，就是 Area 0（0.0.0.0）。Area 0 需要在逻辑上连续；如果被切成几段，用虚连接把各段逻辑接回 Area 0。 | 2026-12-22 用户纠正「骨干区域可以有多个」的误解 |
| G122 | 4 类 ASBR-Summary-LSA 的 Link State ID 是什么？ | ASBR 的 Router ID（不是 ASBR 的网段或接口 IP）。 | 2026-12-22 由 C12 答成「ASBR 的网段」拆分 |
| G123 | 5 类 AS-external-LSA 的 Link State ID 是什么？ | 外部路由的目的网络地址（不管是否汇总，都是该 LSA 描述的目的网络地址；汇总时就是汇总后的网络地址）。 | 2026-12-22 由 C13 不知道拆分；补充「汇总时也成立」 |
| G124 | 5 类 LSA 的 E 位表示什么？0 和 1 分别是哪一型？ | E 位是外部路由的度量值类型：E=0 为 Metric-Type-1，E=1 为 Metric-Type-2（缺省）。 | 2026-12-22 由 C13 不知道拆分 |
| G125 | Metric-Type-1 外部路由的总开销怎么算？ | 到 ASBR 的内部开销 ＋ 外部开销（ASBR 到目的网段）。内部开销也计入，所以不同路由器到同一外部网段的 Cost 可能不同。 | 2026-12-22 用户把 Type1/Type2 说反后拆分 |
| G126 | Metric-Type-2 外部路由的总开销怎么算？它是缺省类型吗？ | 只算外部开销（ASBR 到目的网段），不累加内部开销；它是缺省类型。 |  |
| G127 | 同一个外部前缀，Metric-Type-1 和 Metric-Type-2 谁优先？ | Metric-Type-1 优先于 Metric-Type-2。 |  |
| G128 | 3 类 LSA 和 5 类 LSA 的 Link State ID 有什么共同点？ | 两者填的都是「目的网络的地址」：3 类填的是 OSPF 内另一个区域的网段；5 类填的是外部路由的目的网段，这个网段可以是 OSPF 区域内的网段（只要路由来源是 OSPF 协议外，如静态路由引入）。 | 2026-12-22 由 G123 不知道补充对照卡 |
| G129 | ASBR 引入多条外部路由时，是每条外部路由对应一条 5 类 LSA 吗？能汇总吗？ | 默认是：每条外部网段对应一条 5 类 LSA（Link State ID＝该网段）。可以在 ASBR 上用 asbr-summary 把多条外部路由汇总成一条汇总 LSA（NSSA 内汇总为 7 类），以减少 LSDB 和路由表规模。 | 2026-12-22 用户追问「外部路由是否每条一条 5 类、有无汇总」后新增 |
| G130 | 外部路由汇总后，5 类 LSA 的 Link State ID 和 Network Mask 会变吗？ | 会变：Link State ID 变成汇总后的网络地址（如 172.17.0.0），Network Mask 变成汇总掩码（如 255.255.248.0）；原来的明细 5 类 LSA 不再通告。 | 2026-12-22 用户追问「汇总后 Link State ID 会变吗」后新增 |
| G131 | 什么是「同前缀」？为什么同一前缀会出现多条不同来源的路由？ | 前缀＝网络地址＋掩码（如 192.168.1.0/24），同前缀指两者完全相同。同一个网段可能同时以区域内（1、2 类）、区域间（3 类）、外部（5/7 类）等不同来源出现，这时按优先级选一条。 | 2026-12-22 用户问「同前缀」概念后补充 |
| G132 | 为什么同一个网段会同时出现 3 类 LSA 和 5 类 LSA（同前缀不同来源）？ | 3 类是 ABR 把区域内的网段通告给其他区域；5 类是 ASBR 把从外部引入的网段（如 import-route static/direct/BGP）通告给整个 OSPF 域。两类的 Link State ID 都是这个网段地址，当该网段既由 ABR 区域间通告、又被 ASBR 从外部引入时，同一台路由器就同时收到描述同一前缀的 3 类和 5 类，此时按优先级选 3 类（区域间）优于 5 类（外部）。 | 2026-12-22 用户追问 3 类与 5 类为何同前缀后补充 |
| G133 | ASBR 引入的「外部路由」，目的网段一定是 OSPF 区域外的网段吗？ | 不一定。「外部」指路由来源在 OSPF 协议之外（如静态路由、直连、BGP），不是指目的网段在区域外。被引入的网段可以恰好是 OSPF 区域内的网段，这样同一个网段可能既由 ABR 用 3 类通告、又被 ASBR 用 5 类引入，出现同前缀不同来源。 | 2026-12-22 用户纠正自己的误解并记入笔记 |
| G134 | 骨干区域（Area 0）算 OSPF 的特殊区域吗？ | 不算。特殊区域指 Stub、Totally Stub、NSSA、Totally NSSA 这四种；骨干区域 Area 0 是核心区域，不能配置为 Stub 或 NSSA，不属于特殊区域。 | 2026-12-22 用户把骨干区域列入特殊区域后拆卡 |
| G135 | Stub 区域除了过滤 5 类 LSA，还过滤哪一类？为什么？ | 还过滤 4 类 ASBR-Summary-LSA。因为 Stub 区域不需要知道外部路由的具体网段，也不需要知道 ASBR 怎么走，这些都由 ABR 来处理；4 类只用来指出到 ASBR 的位置，没有 5 类时它也就没有意义。 | 2026-12-22 用户只答出过滤 5 类后拆卡 |
| G136 | Stub 区域的缺省路由由谁、用什么 LSA 下发？目的是什么？ | ABR 同时介于多个区域之间，即使有一个接口在 Stub 区域，它在骨干区域仍看得到 ASBR 的位置和外部路由。所以由 ABR 自动用 3 类 LSA 向 Stub 内所有路由器通告一条缺省路由 0.0.0.0/0；Stub 内访问外部网段时先找 ABR，由 ABR 查自己的完整路由表继续转发出去。 | 2026-12-22 按用户自己的理解重写（ABR 跨区域→知道 ASBR→发缺省→Stub 找 ABR） |
| G137 | Stub 区域的缺省路由是每台路由器自己产生的，还是 ABR 通告的？区域内每台路由器都有吗？ | 缺省路由最终是每台路由器路由表里的一条 0.0.0.0/0，但来源不是各台自己生成：Stub 区域的 ABR 同时连着多个区域，知道 ASBR 的位置，由它用一条 3 类 LSA 通告 0.0.0.0/0，Stub 内每台路由器收到后各自算进自己的路由表，访问外部网段时都先找 ABR。 | 2026-12-22 用户问缺省路由是不是针对单台路由器后拆卡 |
| G138 | Totally Stub 连 3 类 LSA 都过滤，那 ABR 下发的缺省路由还能进来吗？ | 能进来，这是例外。ABR 下发的 0.0.0.0/0 缺省路由本身就是一条 3 类 LSA，是 Totally Stub 唯一保留的 3 类（其余 3 类区域间明细才被过滤），保证区域内仍能访问外部。 | 2026-12-22 用户答 Totally Stub 过滤 3 类后拆卡 |
| G139 | Totally Stub 的配置命令和 Stub 有什么不同？在哪台路由器上配？ | 只在 ABR 上追加 no-summary：进入区域视图 area x，配置 stub no-summary；Stub 区域内其他路由器仍配 stub 即可，不需要也配 no-summary。 | 2026-12-22 用户漏答配置命令后拆卡 |
| G140 | Totally Stub 的 no-summary 关键字，是区域内每台路由器都要配，还是只在 ABR 上配？ | 只在 ABR 上配 no-summary（area x → stub no-summary），区域内其他路由器保持 stub 就行了。「区域内所有路由器都要配」指的是 stub 本身，不是 no-summary。 | 2026-12-22 用户答成每台都要配 no-summary 后拆卡；已核对 05 OSPF特殊区域及其他特性.pptx |
| G141 | 配置 Stub 区域时，是不是区域内所有路由器都必须配置 stub？只配 ABR 行不行？ | 不行。Stub 区域内所有路由器都必须把该区域配置为 Stub，邻居双方的区域类型要一致才能建立邻接关系；这与 Totally Stub 的 no-summary 只在 ABR 上配是两回事。 | 2026-12-22 用户漏答 Stub 限制后拆卡 |
| G142 | Stub 区域能不能引入或接收 AS 外部路由？ | 都不能。Stub 区域内不能引入 AS 外部路由（不能有 ASBR），也不接收 4 类和 5 类 LSA；要访问外部只能靠 ABR 下发的 3 类缺省路由。 | 2026-12-22 用户漏答 Stub 限制后拆卡 |
| G143 | 虚连接（Virtual Link）能不能穿越 Stub 区域？ | 不能。虚连接不能穿越 Stub 区域（也不能穿越 Totally Stub / NSSA 等特殊区域），它只能经过普通区域连回骨干区域。 | 2026-12-22 用户漏答 Stub 限制后拆卡 |
| G144 | NSSA 与 Stub 最关键的区别是什么？NSSA 能不能引入外部路由？ | NSSA 里面可以有 ASBR，Stub 里面不能有 ASBR——这是两者最关键的区别。NSSA 的 ASBR 引入外部路由时产生 7 类 NSSA-LSA（不是 5 类），出 NSSA 时由 ABR 自动转换为 5 类 LSA 注入其他区域。 | 2026-12-22 用户答 D05 时漏「NSSA 可引入外部路由」后拆卡 |
| G145 | NSSA 不接收哪几类 LSA？只说「不收 5 类」全不全？ | 不全。NSSA 不接收 4 类和 5 类 LSA（不学习其他区域引入的外部路由，也不需要 4 类来找那些 ASBR）；但本区域可以自己用 7 类引入外部路由。 | 2026-12-22 用户只答出不收 5 类后拆卡 |
| G146 | Totally NSSA 在 ABR 上加 nssa no-summary 后，LSA 过滤和缺省路由具体发生什么变化？ | 在 ABR 上配置 area x → nssa no-summary 后：ABR 不再向该区域注入 3 类区域间明细 LSA，但仍注入一条 3 类缺省路由 0.0.0.0/0（和 Totally Stub 的缺省例外同理）。本区域仍可以引入外部路由，用 7 类。 | 2026-12-22 用户只答出加 no-summary 后拆卡 |
| G147 | Totally NSSA 的 3 类缺省路由为什么既兜底其他 OSPF 区域、又兜底 AS 外部？普通区域去其他区域靠什么？ | 归根结底是「明细看不看得见」：普通区域里 ABR 注入 3 类区域间明细 LSA，去其他区域按目的网段的明细走，多 ABR 时能各选最优；Totally NSSA 把 3 类明细全过滤、又不收 4/5 类，所以去其他区域和去 AS 外部都没有明细，只能统一靠 ABR 自动下发的 3 类缺省 0.0.0.0/0 兜底交给 ABR，无法按目的网段挑更优 ABR，换来的是 LSDB 和路由表变小。 | 2026-12-22 用户问为何缺省还兜底其他区域后拆卡 |
| SG02_1 | OSPF 主从协商发生在哪个状态？ | ExStart 状态。 | 从 G02 拆出的单问卡 |
| SG02_2 | OSPF 主从协商用什么报文完成？ | 双方发送空的 DD（DBD）报文协商；Hello 报文不负责主从协商。 | 从 G02 拆出的单问卡 |
| SG11_1 | NBMA 的全称和含义是什么？ | Non-Broadcast Multi-Access，非广播多路访问；多路访问但不支持广播。 | 从 G11 拆出的单问卡 |
| SG11_2 | NBMA 的典型链路是什么？ | 典型链路是帧中继。 | 从 G11 拆出的单问卡 |
| SG14_1 | 广播网段中哪些邻居对需要建立邻接到达 Full？ | DR–BDR、DR–每个 DRother、BDR–每个 DRother 需要到达 Full。 | 从 G14 拆出的单问卡 |
| SG14_2 | 广播网段中 DRother 之间是否建立邻接？ | DRother 之间不建邻接、不两两建邻接（不需要到达 Full）。 | 从 G14 拆出的单问卡 |
| SG18_1 | DR/BDR 选举是抢占式的吗？ | 非抢占式；只有当前 DR/BDR 失效时才重新选举。 | 从 G18 拆出的单问卡 |
| SG18_2 | DR/BDR 选举后，新加入的高优先级路由器会怎样？ | 新加入的设备不能直接成为 DR/BDR，会作为 DRother；只有当前 DR/BDR 失效时才重新选举。 | 从 G18 拆出的单问卡 |
| SG21_1 | OSPF 的参考带宽（reference bandwidth）默认是多少？ | 默认 100 Mbit/s。 | 从 G21 拆出的单问卡 |
| SG21_2 | 修改 OSPF 参考带宽的命令是什么？ | 在 OSPF 进程视图用 bandwidth-reference 修改。 | 从 G21 拆出的单问卡 |
| SG21_3 | 修改 OSPF 参考带宽有什么注意点？ | 所有路由器的参考带宽必须一致。 | 从 G21 拆出的单问卡 |
| SG32_1 | RouterDeadInterval 默认是多少秒？ | 默认 40 秒。 | 从 G32 拆出的单问卡 |
| SG43_1 | 由 DR 代表 MA 网段产生的 LSA 是哪一类？ | Type 2 Network-LSA。 | 从 G43 拆出的单问卡 |
| SG46_1 | OSPF 里说的「串口」指哪类接口？ | 指 WAN 串行接口 Serial（通常封装 PPP 或 HDLC，如 V.35 那种老式广域网接口）。 | 从 G46 拆出的单问卡 |
| SG46_2 | OSPF 里说的「串口」是 Console 调试口吗？ | 不是 Console 调试口，Console 口不跑 OSPF；OSPF 里说的「串口」指 WAN 串行接口 Serial（通常封装 PPP 或 HDLC，如 V.35 那种老式广域网接口）。 | 从 G46 拆出的单问卡 |
| SG57_1 | 什么是组播地址？ | 组播地址代表「一组接收者」，发往该地址的报文只有加入该组的设备才接收处理。 | 从 G57 拆出的单问卡 |
| SG57_2 | IPv4 组播地址的范围是多少？ | IPv4 组播地址范围是 224.0.0.0–239.255.255.255。 | 从 G57 拆出的单问卡 |
| SG62_1 | OSPF 中哪些路由器监听 224.0.0.6？ | DR 和 BDR 都监听 224.0.0.6（AllDRouters），不是只有 DR。 | 从 G62 拆出的单问卡 |
| SG68_1 | 1 类 LSA 叫什么？ | 1 类 LSA 叫 Router-LSA（路由器 LSA）。 | 从 G68 拆出的单问卡 |
| SG68_2 | 1 类 LSA 由谁产生？ | 每台 OSPF 路由器都会产生（不是 DR 产生）。 | 从 G68 拆出的单问卡 |
| SG68_3 | 1 类 LSA 描述什么？ | 描述本路由器的直连接口/链路状态与开销。 | 从 G68 拆出的单问卡 |
| SG71_1 | 4 类 LSA 叫什么？ | 4 类 LSA 叫 ASBR-Summary-LSA（ASBR 汇总 LSA）。 | 从 G71 拆出的单问卡 |
| SG74_1 | Network-LSA 是第几类 LSA？ | Network-LSA 是 2 类 LSA。 | 从 G74 拆出的单问卡 |
| SG77_1 | NSSA-LSA 是第几类 LSA？ | NSSA-LSA 是 7 类 LSA。 | 从 G77 拆出的单问卡 |
| SG77_2 | NSSA-LSA 由谁产生？ | 由 NSSA 区域内的 ASBR 产生。 | 从 G77 拆出的单问卡 |
| SG77_3 | NSSA-LSA 在哪里泛洪？ | 只在始发 NSSA 内泛洪；出 NSSA 时由 ABR 转成 5 类。 | 从 G77 拆出的单问卡 |
| SG87_1 | 判断两个 LSA 谁更新时首先比较什么？ | 先比 LS Sequence Number（序列号大者新）。 | 从 G87 拆出的单问卡 |
| SG87_2 | 两个 LSA 的 LS Sequence Number 相同时比较什么？ | 再比 LS Checksum（大者新）。 | 从 G87 拆出的单问卡 |
| SG87_3 | 两个 LSA 的 LS Sequence Number 与 LS Checksum 都相同时比较什么？ | 还相同再比 LS Age。 | 从 G87 拆出的单问卡 |
| SG103_1 | Link State ID 是什么？ | Link State ID 是 LSA 头部字段，和 LS Type、Advertising Router 一起标识一个 LSA，表示「这条 LSA 说的是谁」。 | 从 G103 拆出的单问卡 |
| SG103_2 | 1 类 LSA 的 Link State ID 指什么？ | 1 类＝产生者的 Router ID。 | 从 G103 拆出的单问卡 |
| SG103_3 | 2 类 LSA 的 Link State ID 指什么？ | 2 类＝DR 的接口 IP。 | 从 G103 拆出的单问卡 |
| SG110_1 | 「区域内路由」和 SPF 是什么关系？ | 区域内路由就是 SPF 依据本区域 1、2 类 LSA 算出来的那部分路由（「区域内」是结果的分类名，SPF 是计算方法，不是两种算法）。 | 从 G110 拆出的单问卡 |
| SG110_2 | 区域间路由是用 SPF 算的吗？ | 不用 SPF 树；区域间路由靠 ABR 的 3 类 LSA 带过来的开销相加。 | 从 G110 拆出的单问卡 |
| SG110_3 | 外部路由是用 SPF 算的吗？ | 不用 SPF 树；外部路由靠 5/7 类 LSA。 | 从 G110 拆出的单问卡 |
| SG121_1 | OSPF 的骨干区域有几个？ | 骨干区域只有一个。 | 从 G121 拆出的单问卡 |
| SG121_2 | OSPF 的骨干区域是哪一个？ | 就是 Area 0（0.0.0.0）。 | 从 G121 拆出的单问卡 |
| SG121_3 | Area 0 被切开时怎么办？ | Area 0 需要在逻辑上连续；如果被切成几段，用虚连接把各段逻辑接回 Area 0。 | 从 G121 拆出的单问卡 |
| SG129_1 | ASBR 引入多条外部路由时，每条外部路由都对应一条 5 类 LSA 吗？ | 默认是：每条外部网段对应一条 5 类 LSA（Link State ID＝该网段）。 | 从 G129 拆出的单问卡 |
| SG129_2 | ASBR 引入多条外部路由时能汇总吗？ | 可以。在 ASBR 上用 asbr-summary 把多条外部路由汇总成一条汇总 LSA（NSSA 内汇总为 7 类），以减少 LSDB 和路由表规模。 | 从 G129 拆出的单问卡 |
| SG137_1 | Stub 区域的缺省路由是每台路由器自己产生的，还是由 ABR 通告的？ | 不是各台自己生成：Stub 区域的 ABR 同时连着多个区域，知道 ASBR 的位置，由它用一条 3 类 LSA 通告 0.0.0.0/0。缺省路由最终是每台路由器路由表里的一条 0.0.0.0/0。 | 从 G137 拆出的单问卡 |
| SG137_2 | Stub 区域内每台路由器都有缺省路由吗？ | Stub 内每台路由器收到 ABR 用 3 类 LSA 通告的 0.0.0.0/0 后各自算进自己的路由表，因此每台路由器都有。 | 从 G137 拆出的单问卡 |
| SG145_1 | NSSA 不接收哪几类 LSA？ | 不全（只说「不收 5 类」不全面）：NSSA 不接收 4 类和 5 类 LSA（不学习其他区域引入的外部路由，也不需要 4 类来找那些 ASBR）；但本区域可以自己用 7 类引入外部路由。 | 从 G145 拆出的单问卡 |
| SG05_1 | 完整 LSA 由哪个报文承载？ | 由 LSU 承载完整 LSA。 | 从 G05 拆出的单问卡 |
| SG05_2 | 缺失或过期的 LSA 由哪个报文请求？ | 由 LSR 请求缺失或过期的 LSA。 | 从 G05 拆出的单问卡 |
| SG05_3 | LSR 在什么状态下请求缺失或过期的 LSA？ | 在 Loading 状态下请求缺失或过期的 LSA。 | 从 G05 拆出的单问卡 |
| SG12_1 | OSPF 的 NBMA 网络是否选举 DR/BDR？ | 选举 DR/BDR；邻接关系规则与 Broadcast 相同。 | 从 G12 拆出的单问卡 |
| SG15_2 | P2P 网络邻居之间是什么关系？ | 邻居之间都建立邻接关系（Full）。 | 从 G15 拆出的单问卡 |
| SG15_4 | P2MP 网络邻居之间是什么关系？ | 邻居之间都建立邻接关系（Full）。 | 从 G15 拆出的单问卡 |
| SG19_1 | 接口的 DR 优先级默认是多少？ | 默认是 1。 | 从 G19 拆出的单问卡 |
| SG19_2 | 接口的 DR 优先级设为 0 表示什么？ | 设为 0 表示该接口不参与 DR/BDR 选举，只能成为 DRother。 | 从 G19 拆出的单问卡 |
| SG23_1 | 接口 Cost 的计算公式是什么？ | 接口 Cost ＝ 参考带宽 ÷ 接口带宽。 | 从 G23 拆出的单问卡 |
| SG23_2 | 接口 Cost 的计算结果怎么取整？ | 结果取整且最小为 1。 | 从 G23 拆出的单问卡 |
| SG35_1 | Broadcast 网络是否选举 DR/BDR？ | Broadcast 选举 DR/BDR。 | 从 G35 拆出的单问卡 |
| SG35_3 | P2P 网络是否选举 DR/BDR？ | P2P 不选举 DR/BDR。 | 从 G35 拆出的单问卡 |
| SG44_1 | RouterDeadInterval 与 HelloInterval 的倍数关系是什么？ | RouterDeadInterval ＝ 4 × HelloInterval。 | 从 G44 拆出的单问卡 |
| SG44_2 | 在同一接口上修改 Hello 间隔后，Dead 间隔怎么变？ | 在同一接口上把 Hello 间隔改了，Dead 会自动变成其 4 倍。 | 从 G44 拆出的单问卡 |
| SG49_1 | P2MP 是多路访问吗？ | P2MP 是一台对多台的连接（一种多路访问形态）。 | 从 G49 拆出的单问卡 |
| SG49_2 | P2MP 支持广播/组播吗？ | P2MP 不支持广播/组播。 | 从 G49 拆出的单问卡 |
| SG49_3 | OSPF 在 P2MP 网络上是否选举 DR/BDR？ | 因为 P2MP 不支持广播/组播，OSPF 不选 DR/BDR。 | 从 G49 拆出的单问卡 |
| SG59_1 | 224.0.0.5 是什么地址？ | 224.0.0.5 是 AllSPFRouters（所有运行 OSPF 的路由器）组播地址；Hello 报文发往该地址。 | 从 G59 拆出的单问卡 |
| SG59_2 | 谁监听 224.0.0.5？ | 所有运行 OSPF 的路由器都监听。 | 从 G59 拆出的单问卡 |
| SG69_1 | 2 类 LSA 叫什么？ | Network-LSA（网络 LSA），描述该 MA 网段内与 DR 建邻接的路由器及网段掩码。 | 从 G69 拆出的单问卡 |
| SG69_2 | 2 类 LSA 由谁产生？ | 由 DR 产生。 | 从 G69 拆出的单问卡 |
| SG72_1 | 5 类 LSA 叫什么？ | AS-external-LSA（AS 外部 LSA）。 | 从 G72 拆出的单问卡 |
| SG72_2 | 5 类 LSA 由谁产生？ | 由 ASBR 产生。 | 从 G72 拆出的单问卡 |
| SG75_1 | ASBR-Summary-LSA 是第几类 LSA？ | 4 类 LSA，用于描述到 ASBR 的路由（Link State ID 是 ASBR 的 Router ID）。 | 从 G75 拆出的单问卡 |
| SG75_2 | ASBR-Summary-LSA 由谁产生？ | 由 ABR 产生。 | 从 G75 拆出的单问卡 |
| SG78_1 | 5 类 AS-external-LSA 的泛洪范围是什么？ | 通告到所有区域（整个 OSPF 域），但 Stub 区域和 NSSA 区域除外。 | 从 G78 拆出的单问卡 |
| SG90_1 | Router-LSA（1 类）描述的是什么信息？ | 每台路由器都会产生，描述该路由器直连接口/链路状态和开销（如接口 Cost、邻居）。 | 从 G90 拆出的单问卡 |
| SG90_2 | Router-LSA（1 类）在哪里泛洪？ | 只在所属区域内泛洪。 | 从 G90 拆出的单问卡 |
| SG104_1 | 什么是区域内路由？ | 目的地就在本区域内的路由（Intra-Area）；3 类 Network Summary 是区域间路由，不是区域内路由。 | 从 G104 拆出的单问卡 |
| SG104_2 | 区域内路由的计算依赖哪两类 LSA 经 SPF 算出？ | 由 Router-LSA（1 类）和 Network-LSA（2 类）经 SPF 算出。 | 从 G104 拆出的单问卡 |
| SG111_1 | ABR 的接口分属多个区域时，它如何产生 Router-LSA？ | ABR 会为每个所属区域各产生一份 Router-LSA，每份只描述该区域内的接口。 | 从 G111 拆出的单问卡 |
| SG111_2 | 本区域 SPF 树上的网段会不会属于别的区域？ | 不会。1、2 类 LSA 只在区域内泛洪，所以本区域 SPF 树上的节点和网段都属于本区域，不会出现其他区域的网段。 | 从 G111 拆出的单问卡 |
| SG124_1 | 5 类 LSA 的 E 位表示什么？ | E 位是外部路由的度量值类型。 | 从 G124 拆出的单问卡 |
| SG124_2 | 5 类 LSA 的 E=0 表示哪一型外部路由？ | E=0 为 Metric-Type-1。 | 从 G124 拆出的单问卡 |
| SG124_3 | 5 类 LSA 的 E=1 表示哪一型外部路由？ | E=1 为 Metric-Type-2（缺省）。 | 从 G124 拆出的单问卡 |
| SG131_1 | 什么是「同前缀」？ | 前缀＝网络地址＋掩码（如 192.168.1.0/24），同前缀指两者完全相同。 | 从 G131 拆出的单问卡 |
| SG131_2 | 为什么同一前缀会出现多条不同来源的路由？ | 同一个网段可能同时以区域内（1、2 类）、区域间（3 类）、外部（5/7 类）等不同来源出现；这时按优先级选一条。 | 从 G131 拆出的单问卡 |
| SG141_1 | 配置 Stub 区域时，只配 ABR 行不行？ | 不行。Stub 区域内所有路由器都必须把该区域配置为 Stub，邻居双方的区域类型要一致才能建立邻接关系；这与 Totally Stub 的 no-summary 只在 ABR 上配是两回事。 | 从 G141 拆出的单问卡 |
| SG147_1 | Totally NSSA 的 3 类缺省路由为什么能兜底其他 OSPF 区域？ | 归根结底是「明细看不看得见」：Totally NSSA 把 3 类明细全过滤，去其他区域没有明细，只能统一靠 ABR 自动下发的 3 类缺省 0.0.0.0/0 兜底交给 ABR，无法按目的网段挑更优 ABR，换来的是 LSDB 和路由表变小。 | 从 G147 拆出的单问卡 |
| SG147_2 | Totally NSSA 的 3 类缺省路由为什么能兜底 AS 外部？ | Totally NSSA 不收 4/5 类，去 AS 外部没有明细，只能统一靠 ABR 自动下发的 3 类缺省 0.0.0.0/0 兜底交给 ABR，无法按目的网段挑更优 ABR，换来的是 LSDB 和路由表变小。 | 从 G147 拆出的单问卡 |
| SG147_3 | 普通区域去其他 OSPF 区域靠什么？ | 普通区域里 ABR 注入 3 类区域间明细 LSA，去其他区域按目的网段的明细走，多 ABR 时能各选最优。 | 从 G147 拆出的单问卡 |
| SG01_1 | OSPF 五种报文中，用于确认收到的 LSA 的是哪一种报文？ | LSAck（Link State Acknowledgment，链路状态确认报文），用于确认收到的 LSA。 | 从 G01 拆出的单问卡 |
| SG10_2 | Type 3（Network Summary-LSA）在什么范围传播？ | 在区域之间传播，用于向一个区域通告另一个区域的路由/网段前缀。 | 从 G10 拆出的单问卡 |
| SG13_1 | 广播网段中 DRother 与 DRother 之间最终停在哪个状态？ | 停在 2-Way（不是 Init）。只建邻居不建邻接，以减少邻接数量和重复泛洪。 | 从 G13 拆出的单问卡 |
| SG16_1 | LSA 是 OSPF 的一种报文类型吗？ | 不是。OSPF 只有 Hello、DD、LSR、LSU、LSAck 五种报文；LSA（链路状态通告）是数据条目，不是报文类型。 | 从 G16 拆出的单问卡 |
| SG16_2 | LSA 和 LSU 是什么关系？ | LSA（链路状态通告）是数据条目，装在 LSU 报文中传播，一个 LSU 可携带一个或多个 LSA。 | 从 G16 拆出的单问卡 |
| SG20_1 | DR/BDR 选举是基于设备还是基于接口？ | 基于接口（每个广播/NBMA 网段独立选举）。 | 从 G20 拆出的单问卡 |
| SG20_2 | 同一台路由器在不同网段的 DR/BDR 角色一样吗？ | 可以不一样：同一台路由器在不同网段可以是不同角色。 | 从 G20 拆出的单问卡 |
| SG24_1 | 默认参考带宽 100 Mbit/s 下，百兆接口的 Cost 是多少？ | 1（100/100＝1）。 | 从 G24 拆出的单问卡 |
| SG24_2 | 默认参考带宽 100 Mbit/s 下，千兆接口的 Cost 是多少？ | 也是 1（100/1000＝0.1，取整后为 1）；GE 接口默认 Cost 也是 1。 | 从 G24 拆出的单问卡 |
| SG39_1 | OSPF 用什么算法计算路由？ | SPF（Shortest Path First，最短路径优先）算法。 | 从 G39 拆出的单问卡 |
| SG39_2 | OSPF 计算路由时每台路由器以什么为树根？ | 每台路由器以自己为根，生成一棵无环的最短路径树。 | 从 G39 拆出的单问卡 |
| SG45_1 | OSPF 接口的缺省网络类型是怎么确定的？ | 按物理接口与数据链路层封装自动确定。 | 从 G45 拆出的单问卡 |
| SG45_4 | P2MP 在 OSPF 中是否有缺省网络类型？ | P2MP 无缺省网络类型，需手工指定。 | 从 G45 拆出的单问卡 |
| SG45_5 | OSPF 接口的网络类型能否手工修改？ | 可以，但邻居两端必须一致。 | 从 G45 拆出的单问卡 |
| SG45_6 | 手工修改 OSPF 接口网络类型用什么命令？ | 接口命令 ospf network-type。 | 从 G45 拆出的单问卡 |
| SG55_1 | 查看 OSPF 路由表用什么命令？ | display ospf routing。 | 从 G55 拆出的单问卡 |
| SG55_2 | OSPF 路由表与全局路由表命令有什么区别？ | 全局路由表用 display ip routing-table；两者是两张不同的表。 | 从 G55 拆出的单问卡 |
| SG60_1 | 224.0.0.6 是什么组播地址？ | 224.0.0.6 是 AllDRouters（所有 DR/BDR）地址。 | 从 G60 拆出的单问卡 |
| SG60_2 | 224.0.0.6 由谁监听？ | 只有 DR/BDR 监听；DRother 向 DR/BDR 发送更新时使用。 | 从 G60 拆出的单问卡 |
| SG64_1 | OSPF 里「使能接口」是什么意思？ | 让接口参与 OSPF（被划入某个区域）；没使能的接口不参与 OSPF。 | 从 G64 拆出的单问卡 |
| SG64_2 | 被 OSPF 使能的接口才会做什么？ | 被使能的接口才会收发 OSPF 报文、建邻居、把直连网段宣告进 OSPF。 | 从 G64 拆出的单问卡 |
| SG70_1 | 3 类 LSA 叫什么？ | Network Summary-LSA（网络汇总 LSA）。 | 从 G70 拆出的单问卡 |
| SG70_2 | 3 类 LSA 由谁产生？ | 由 ABR 产生。 | 从 G70 拆出的单问卡 |
| SG73_1 | 7 类 LSA 叫什么？ | NSSA-LSA（NSSA 外部 LSA）。 | 从 G73 拆出的单问卡 |
| SG76_1 | AS-external-LSA 是第几类 LSA？ | 5 类 LSA。 | 从 G76 拆出的单问卡 |
| SG76_2 | AS-external-LSA 由谁产生？ | 由 ASBR 产生，描述到达 OSPF 域外的路由。 | 从 G76 拆出的单问卡 |
| SG76_3 | AS-external-LSA 通告到哪些区域？ | 通告到所有区域（Stub、NSSA 除外）。 | 从 G76 拆出的单问卡 |
| SG85_1 | DD 报文的 MS 位是什么含义？ | MS=1 表示发送方是 Master，MS=0 表示 Slave。 | 从 G85 拆出的单问卡 |
| SG85_2 | DD 主从协商中谁当 Master？ | Router ID 大的一方成为 Master，由 Master 控制 DD 序列号。 | 从 G85 拆出的单问卡 |
| SG95_1 | Router-LSA 中包含哪三种 Link Type？ | Point-to-Point（P2P）、TransNet、StubNet。 | 从 G95 拆出的单问卡 |
| SG109_1 | OSPF 的区域内路由由哪类 LSA 算出来？ | 本区域的 1 类 Router-LSA ＋ 2 类 Network-LSA（通过 SPF 计算）。 | 从 G109 拆出的单问卡 |
| SG109_2 | OSPF 的区域间路由由哪类 LSA 算出来？ | ABR 产生的 3 类 Network Summary-LSA。 | 从 G109 拆出的单问卡 |
| SG109_3 | OSPF 的外部路由由哪类 LSA 算出来？ | ASBR 产生的 5 类 AS-external-LSA，或 NSSA 内的 7 类 NSSA-LSA。 | 从 G109 拆出的单问卡 |
| SG116_1 | 3 类 LSA 的 Metric 是 ABR 怎么得到的？ | ABR 自己就连着源区域，它用源区域的 1、2 类 LSA 跑 SPF，算出自己到该网段的 Cost，把这个值填进 3 类 LSA 的 Metric。 | 从 G116 拆出的单问卡 |
| SG116_2 | 其他区域的路由器怎么用 3 类 LSA 的 Metric 计算到目的网段的 Cost？ | 其他区域的路由器用「自己到 ABR 的 Cost + 这个 Metric」算出自己到该网段的 Cost。 | 从 G116 拆出的单问卡 |
| SG126_1 | Metric-Type-2 外部路由的总开销怎么算？ | 只算外部开销（ASBR 到目的网段），不累加内部开销。 | 从 G126 拆出的单问卡 |
| SG126_2 | Metric-Type-2 是外部路由的缺省类型吗？ | 是，Metric-Type-2 是缺省类型。 | 从 G126 拆出的单问卡 |
| SG135_1 | Stub 区域除了过滤 5 类 LSA，还过滤哪一类 LSA？ | 还过滤 4 类 ASBR-Summary-LSA。 | 从 G135 拆出的单问卡 |
| SG135_2 | 为什么 Stub 区域还要过滤 4 类 ASBR-Summary-LSA？ | 因为 Stub 区域不需要知道外部路由的具体网段，也不需要知道 ASBR 怎么走，这些都由 ABR 来处理；4 类只用来指出到 ASBR 的位置，没有 5 类时它也就没有意义。 | 从 G135 拆出的单问卡 |
| SG144_1 | NSSA 与 Stub 最关键的区别是什么？ | NSSA 里面可以有 ASBR，Stub 里面不能有 ASBR。 | 从 G144 拆出的单问卡 |
| SG144_2 | NSSA 能不能引入外部路由？ | 能。NSSA 的 ASBR 引入外部路由时产生 7 类 NSSA-LSA（不是 5 类），出 NSSA 时由 ABR 自动转换为 5 类 LSA 注入其他区域。 | 从 G144 拆出的单问卡 |
| SG79_补1 | 7 类 LSA 的泛洪范围是什么？ | 只在始发的 NSSA 区域内泛洪。 | 从 G79 补拆的单问卡 |
| SG79_补2 | 7 类 LSA 不能直接进入哪个区域？ | 不能直接进入 Area 0。 | 从 G79 补拆的单问卡 |
| SG79_补3 | 7 类 LSA 出 NSSA 时由 ABR 转换成哪类 LSA？ | 出 NSSA 时由 ABR 转换成 5 类。 | 从 G79 补拆的单问卡 |
| SG136_补1 | Stub 区域内路由器访问外部网段时如何转发？ | Stub 内访问外部网段时先找 ABR，由 ABR 查自己的完整路由表继续转发出去。 | 从 G136 补拆的单问卡 |
| G148 | OSPF 里说的「路由器角色」这个词指的是什么？ | 「角色」就是身份的意思。按接口连在哪个区域、有没有引入外部路由给路由器贴身份标签：R1 所有接口都在 Area 1 → 内部路由器；R2 一个接口连 Area 0、一个接口连 Area 1 → ABR；R3 用 import-route 把静态路由引进 OSPF → ASBR；若 R2 是 NSSA 的 ABR 且做了 7 类转 5 类 → 同时贴两个标签，ABR 兼 ASBR（就像公司里一个人同时是研发经理兼项目负责人）。 | 2026-12-22 用户认可 R1/R2/R3 的例子，按该例子重写 |
| G149 | OSPF 里说的「收敛」是什么意思？ | 指网络拓扑结构变化时，OSPF 能正确反映真实的网络拓扑：变化通过 LSA 同步给所有路由器，大家重新算路由，直到全网路由器都拿到一致、正确的新路由表。从变化发生到全网算完的这段时间就是收敛时间。 | 2026-12-22 用户问「收敛指的是什么」后补的前置概念卡 |
| G150 | FRR（快速重路由）是什么意思？ | Fast ReRoute，快速重路由：提前算好备份的邻居下一跳（用 LFA 算出来、不会构成环路的那个邻居），等直连的链路一断，不等 OSPF 重新收敛，直接把流量转给这个邻居。 | 2026-12-22 用户答不出 SE05_1 后补的前置概念卡 |
| G151 | LFA（无环替代）里的「无环」对备份邻居 N 有什么要求？ | 要求备份邻居 N 去目的地 D 的最短路径不能经过本路由器 S，否则流量发出去又绕回 S 形成环路。判断条件：从 N 到 D 的开销严格小于「N 到 S 再到 D」的开销，满足才可当备份下一跳。 | 2026-12-22 用户答不出 SE05_1 后补的前置概念卡 |
| G152 | OSPF IP FRR 备份的是一条端到端的完整路径，还是本路由器的备份下一跳？ | 备份的是本路由器去某条路由（目的网段）的备份下一跳，也就是一个直连邻居；后面的路怎么走由那个邻居按它自己的路由表走。例：S 去网段 D 主下一跳是 R1，LFA 选出邻居 R2 作备份下一跳，S—R1 断开时 S 把去 D 的下一跳直接换成 R2，不用等重新收敛。 | 2026-12-22 用户问「备用线路从哪到哪」后拆卡 |
| G153 | BFD 的全称和中文名是什么？ | Bidirectional Forwarding Detection，双向转发检测。它用来快速检测两台设备之间链路的转发故障，检测时间可以到毫秒级，比 OSPF 自己的 Hello/Dead（默认 10s/40s）快得多。 | 2026-12-22 用户问 BFD 是什么后补的前置概念卡 |
| G154 | OSPFv3 与 OSPFv2 在区域划分和路由器类型上一致吗？ | 一致。OSPFv3 仍沿用 v2 的区域划分（骨干区域 Area 0、普通区域、特殊区域）和路由器角色（内部路由器、ABR、ASBR）。 | 2026-12-22 用户答不出 F01 后拆卡 |
| G155 | OSPFv3 与 OSPFv2 在五种报文和邻居状态机上一致吗？ | 一致。仍是 Hello、DD、LSR、LSU、LSAck 五种报文，邻居状态机（Down→Init→2-Way→ExStart→Exchange→Loading→Full）也与 v2 相同。 | 2026-12-22 用户答不出 F01 后拆卡 |
| G156 | OSPFv3 与 OSPFv2 在 DR/BDR 选举、LSA 泛洪和路由计算上一致吗？ | 一致。DR/BDR 选举规则、LSA 泛洪机制、SPF 路由计算过程都不变；路由优先级、度量值等路由计算参数也和 v2 一样。 | 2026-12-22 用户答不出 F01 后拆卡 |
| G157 | OSPFv3 的邻居是用什么标识的？ | 只用 Router ID 标识邻居，不再用接口 IP 地址（v2 里邻居是用接口的 IP 地址来标识的）。 | 2026-12-22 用户答 F02 只说出「支持 IPv6」后拆卡 |
| G158 | OSPFv3 的报文和 LSA 在 IP 地址处理上相比 v2 有什么变化？ | 去掉了 IP 地址的含义并重构了报文和 LSA 格式：报文源地址用链路本地地址，Router-LSA/Network-LSA 只描述拓扑不再带地址掩码，IPv6 前缀改由新增的 LSA 承载。 | 2026-12-22 用户答 F02 只说出「支持 IPv6」后拆卡 |
| G159 | OSPFv3 的 LSA 头部用什么来定义泛洪范围？ | 用 LS Type 字段里的 S2/S1 两位来定义泛洪范围（取代了 v2 里靠 LS Type 数值约定泛洪范围的做法）；LS Type 同时扩展到 2 字节，含 U、S2/S1、Function Code。 | 2026-12-22 用户答 F02 只说出「支持 IPv6」后拆卡 |
| G160 | OSPFv3 里说的「链路（link）」指的是什么？ | 指一条二层直连的链路：一根点对点连线、或者一个以太网段（同一个广播域）。链路是「直接连在一起的那一段」，不是整个区域，也不是整张网络。 | 2026-12-22 用户问「什么叫链路」后补的前置概念卡 |
| G161 | 什么是 IPv6 的链路本地地址？ | 以 FE80::/10 开头的 IPv6 地址，特点是只在本链路内有效：接口开 IPv6 后自动生成，路由器不会把它转发到其他链路。OSPFv3 的报文源地址和路由下一跳默认就用它。 | 2026-12-22 用户问「什么叫链路本地地址」后补的前置概念卡 |
| G162 | IPv6 地址的基本书写格式是什么？ | 128 位，分成 8 组，每组 4 位十六进制数，组与组之间用冒号隔开，例如 2001:0db8:0000:0000:0000:0000:0000:0001；每组前面的 0 可以省略。 | 2026-12-22 用户看不懂 IPv6 地址写法后补的前置常识卡 |
| G163 | IPv6 地址里的「::」是什么意思？ | 代表连续的一段全 0 的组，用来把地址写短。例如 FE80::21A:2BFF:FE3C:4D5E 完整写是 FE80:0000:0000:0000:021A:2BFF:FE3C:4D5E，:: 代替了中间 3 组 0000。一个地址里 :: 只能出现一次，否则无法判断每组该补几位。 | 2026-12-22 用户问「前面的两个冒号是什么意思」后补的前置常识卡 |
| G164 | IPv6 地址后面的「/数字」（前缀长度）是什么意思？ | 表示这个地址前多少位是「网络前缀」，相当于 IPv4 的掩码长度；剩下的位是接口 ID（主机部分）。例：/64 表示前 64 位是前缀、后 64 位给接口用；FE80::/10 表示前 10 位固定是链路本地地址那一段。 | 2026-12-22 用户问前缀长度意义后补的前置常识卡 |
| G165 | IPv6 里怎么判断两个地址在不在同一个网段？ | IPv6 仍然有网段（子网）：前缀长度相同、且前缀位完全相同，就在同一个网段。例：2001:db8:1::1/64 和 2001:db8:1::2/64 同网段；2001:db8:1::1/64 和 2001:db8:2::1/64 不同网段。前缀长度不一样就一定不在同一个网段。 | 2026-12-22 用户问 IPv6 网段怎么判断后补的前置常识卡 |
| G166 | 「链路」和「网段」是一回事吗？ | 不是一回事，但常规下等效：链路是二层概念（直连的广播域），网段是三层概念（前缀相同的地址集合）；常规部署一条链路配一个网段，两者一一对应。但一条链路上可以有多个网段（主/从地址、IPv6 多前缀），所以不完全等价——OSPFv3 接口不在同一网段、只要在同一条链路上也能建邻居。 | 2026-12-23 按用户确认的理解改写（二层/三层、常规下等效） |
| G167 | 同一条二层链路上为什么可以有多个网段？需要路由器来隔开吗？ | 不需要。网段是按 IP 前缀（地址+掩码）逻辑划分的，不是路由器物理隔出来的。一个接口可以配多个 IP 地址（IPv4 的 from/secondary 地址）、IPv6 接口本来就可以配多个前缀，或者同一广播域里不同设备配了不同前缀，这一条链路上就存在多个网段。路由器只是用来把不同网段三层互通，不是「划分网段」的前提。 | 2026-12-22 用户问「没有路由器怎么会有两个网段」后拆卡 |
| G168 | 「一条链路上有多个网段」是 IPv6 才有的吗？IPv4 也是这样吗？ | 不是 IPv6 特有，IPv4 也一样：IPv4 也有网段（网络地址＋掩码），按前缀判断是否同网段；一个接口也可以配主地址和从地址（secondary）两个不同网段，同一条二层链路上就有多个网段。网段从来是三层按前缀划分的概念，和二层链路不是一回事，IPv4、IPv6 都一样。 | 2026-12-22 用户问「这是 IPv6 特有吗」后拆卡 |
| G169 | IPv4 接口的「主地址」和「从地址」是什么？ | 一个接口可以配多个 IPv4 地址：第一个配的是主地址（ip address 192.168.1.1 24），再配的加 sub 参数的是从地址（ip address 192.168.2.1 24 sub）。从地址让同一接口属于多个网段。 | 2026-12-22 用户问主地址/从地址后补的前置常识卡 |
| G170 | 内部路由器的定义是什么？ | 所有接口都属于同一个区域的 OSPF 路由器。 | 2026-12-23 从 C17 拆出的单问卡 |
| G171 | ABR 的定义是什么？ | 接口分别连接两个及以上不同区域的 OSPF 路由器（通常至少有一个接口在骨干区域 Area 0）。 | 2026-12-23 从 C17 拆出的单问卡 |
| G172 | ASBR 的定义是什么？ | 引入了外部路由（把 OSPF 协议外的路由引进 OSPF）的 OSPF 设备。 | 2026-12-23 从 C17 拆出的单问卡 |
| G173 | BFD 会话建立时状态是怎么变化的？ | 双端互相发送 BFD 控制报文：初始是 Down 状态，收到对端报文后进入 Init，双方协商确认后进入 Up 状态，会话才建立。 | 2026-12-23 用户主动补充的 BFD 会话建立过程 |
| G174 | OSPFv3 的 Router ID 用的是 IPv4 点分十进制格式还是 IPv6 地址？ | 仍然是 32 位的 IPv4 点分十进制格式（如 1.1.1.1），和 IPv6 地址无关；它必须保证自治系统内唯一。 | 2026-12-23 用户答成「改成 IPv6 地址作 Router ID」后拆卡 |
| G175 | OSPFv3 没配置 Router ID 会怎样？会自动从接口地址里选吗？ | 不会。OSPFv3 必须手工指定 Router ID，若未指定 Router ID，OSPFv3 进程无法运行（不像 OSPFv2 会自动从 Loopback 或物理接口里选）。 | 2026-12-23 用户答错 F03 后拆卡 |
| G176 | OSPFv3 使用的组播地址是哪两个？ | FF02::5（所有 OSPFv3 路由器）和 FF02::6（所有 DR/BDR）。 | 2026-12-23 从 F06 拆出的单问卡 |
| G177 | OSPFv3 报文的协议号（Next Header）是多少？ | 89（Next Header 字段值为 89）。 | 2026-12-23 从 F06 拆出的单问卡 |
| G178 | OSPFv3 的报文头相比 v2 有什么变化？ | Version 字段为 3；新增 1 字节的 Instance ID（缺省 0）；移除了所有认证字段。 | 2026-12-23 从 F06 拆出的单问卡 |
| G179 | OSPF 有五种报文，「报文头」指的是哪一种的？ | 五种报文（Hello、DD、LSR、LSU、LSAck）共用的那一段公共头部，不是特指某一种。v2 的报文头有：Version、Type、Packet Length、Router ID、Area ID、Checksum、AuType、Authentication；之后才是各自不同的报文主体。 | 2026-12-23 用户问「v2 报文头指的是哪一种」后补的前置概念卡 |
| G180 | OSPFv3 的 Hello 报文相比 v2 去掉了哪个字段？ | 去掉了 Network Mask（网络掩码）字段。因为 OSPFv3 基于链路运行、不再基于网段，Hello 报文里不再需要掩码。 | 2026-12-23 用户答不出 F07 后拆卡 |
| G181 | OSPFv3 的 Hello 报文相比 v2 新增了什么字段？ | 新增 4 字节的 Interface ID（接口 ID）字段，用来在链路上标识接口。 | 2026-12-23 用户答不出 F07 后拆卡 |
| G182 | OSPFv3 的 Hello 报文 Options 字段相比 v2 有什么变化？ | Options 扩展到 3 字节，并新增 R 位（路由器有转发能力）和 V6 位（参与 IPv6 路由计算）。 | 2026-12-23 用户答不出 F07 后拆卡 |
| G183 | OSPF 报文里的 Options 字段是什么？ | 描述（这台路由器支持的）能力的字段：用一组 bit 表示支持哪些特性，邻居间在 Hello/DD 报文里交换它确认能力匹配。如 E 位（支持处理外部路由）、N/P 位（NSSA）、MC 位（组播）；OSPFv3 的 Options 扩到 3 字节，新增 R 位、V6 位。 | 2026-12-24 用户问 Options 是什么后补的前置概念卡 |
| G184 | OSPFv3 与 OSPFv2 的网络类型一致吗？ | 一致。OSPFv3 仍支持 Broadcast、NBMA、P2P、P2MP 四种网络类型，DR/BDR 选举规则也沿用 v2。 | 2026-12-26 用户答 F01 漏「网络类型」后拆卡 |
| G185 | 链路本地地址是「固定地址」吗？它和 127.0.0.1 有什么区别？ | 不是固定地址。链路本地地址是本链路内专用的地址：接口开 IPv6 后按接口自动生成，同一台路由器不同接口通常各不相同，只在本链路有效、不会被转发到别的链路。127.0.0.1 是本机回环地址，永远指向设备自己、与接口无关。 | 2026-12-26 用户答 G161 时误认为链路本地地址是固定地址（类比 127.0.0.1）后补卡 |
| G186 | 链路本地地址出了本链路会变成公网 IPv6 地址吗？跨网络用什么地址？ | 不会。链路本地地址只在本链路有效，既不会被路由器转发，也不会被改写成别的地址，出了本链路就不可达。跨网络走的是接口上另一个全球单播地址，属于各自不同的地址，不存在地址转换：IPv6 没有 NAT，路由过程中源、目的地址不变。 | 2026-12-26 用户问「出了链路是不是转成公网地址」后补卡 |
| F11_1 | 启动 OSPFv3 进程并指定 Router ID 的命令怎么写？ | 系统视图下 ospfv3 1 进入 OSPFv3 进程视图，再 router-id x.x.x.x 指定 Router ID。 | 2026-12-26 从 F11 拆出的单问卡。易混：v3 必须手工指定 Router ID，不指定进程无法运行，不会自动选举。 |
| F11_2 | 接口下启用 OSPFv3 并划入区域的命令怎么写？ | 接口视图下 ospfv3 1 area 1 [instance n]（一条命令，进程号在前、区域号在后）。 | 2026-12-26 从 F11 拆出的单问卡。易混：v3 是在接口视图下启用，不是像 v2 那样在区域视图用 network 网段声明。 |
| F11_3 | OSPFv3 的三条查看命令是什么？ | display ospfv3 peer（邻居）、display ospfv3 lsdb（LSDB）、display ospfv3 routing（路由）。 | 2026-12-26 从 F11 拆出的单问卡。易混：前缀是 display ospfv3，别写成 v2 的 display ospf。 |

## 08 BGP核心知识（62 张）

| ID | 问题 | 答案 | 备注 |
|---|---|---|---|
| BGP001 | BGP 属于哪一类路由协议？ | AS 之间的外部网关协议（EGP），属于路径矢量协议。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP002 | BGP 的报文由什么协议承载？ | TCP，端口号 179。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP003 | BGP 的邻居是自动发现的吗？ | 不是。BGP 邻居必须手工指定，并且去往邻居地址的路由要先存在。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP004 | BGP 邻居建立后，路由是周期性整表刷新吗？ | 不是。建立邻居时发送整表，之后只发送增量更新；平时靠 Keepalive 保活。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP005 | 华为设备上 BGP 路由的优先级是多少？ | EBGP 和 IBGP 都是 255。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP006 | BGP 有哪五种报文？ | Open、Update、Notification、Keepalive、Route-Refresh。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP007 | BGP 的 Notification 报文有什么作用？ | 检测到错误时报告错误并断开邻居关系。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP008 | BGP 的 Route-Refresh 报文有什么作用？ | 不断开邻居，请求对端重新发送路由，用于路由策略变化后刷新。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP009 | 华为设备上 BGP 的 Keepalive 和 Hold Time 默认值是多少？ | Keepalive 60 秒，Hold Time 180 秒。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP010 | 查看 BGP 邻居状态用什么命令？ | display bgp peer。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP011 | EBGP 邻居和 IBGP 邻居的区别是什么？ | EBGP 是不同 AS 之间的邻居，默认 TTL 为 1，要求直连；IBGP 是同一 AS 内的邻居，可以多跳，常用 Loopback 建邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP012 | EBGP 邻居默认 TTL 是多少？ | 默认 TTL 为 1，所以默认要求直连。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP013 | 按顺序说出 BGP 邻居的六种状态。 | Idle → Connect → Active → OpenSent → OpenConfirm → Established。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP014 | BGP 邻居停在 Active 状态，最可能是什么原因？ | TCP 连接建立不起来：去往邻居的路由不通、对端没有配置自己、认证失败。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP015 | BGP 邻居停在 OpenSent 状态，最可能是什么原因？ | Open 报文参数不匹配：AS 号配置错误，或两端 Router ID 相同。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP016 | 建立 BGP 邻居时，对两端的 Router ID 有什么要求？ | 两端的 BGP Router ID 不能相同。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP017 | 建立 IBGP 邻居时使用 Loopback 地址，需要额外配置什么？ | peer x.x.x.x connect-interface LoopBack0，指定建立连接的源接口。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP018 | 用 network 命令向 BGP 通告一条路由需要满足哪两个条件？ | 该路由已经存在于 IP 路由表中；掩码与 network 命令中的掩码完全一致。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP019 | BGP 路由的三种产生方式是什么？ | network 通告、import-route 引入、aggregate 聚合。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP020 | BGP 只把什么样的路由发给邻居？ | 只把最优的、且下一跳可达的路由发给邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP021 | 路由器从 EBGP 邻居学到一条路由，会发给哪些邻居？ | 会发给所有邻居，包括 IBGP 和 EBGP 邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP022 | 路由器从 IBGP 邻居学到一条路由，会发给哪些邻居？ | 只发给 EBGP 邻居，不发给其他 IBGP 邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP023 | 什么是 IBGP 水平分割？ | 从 IBGP 邻居学到的路由不再传给其他 IBGP 邻居，用于防环。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP024 | BGP 向 EBGP 邻居通告路由时，下一跳怎么变化？ | 下一跳改为通告方自己的地址。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP025 | BGP 向 IBGP 邻居通告路由时，下一跳默认怎么处理？ | 默认保持不变。IBGP 邻居学到的下一跳可能是不可达的地址，路由因此无效，需要在通告方配置 peer x.x.x.x next-hop-local。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP026 | BGP 路径属性分为哪四类？ | 公认必遵、公认任意、可选过渡、可选非过渡。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP027 | 三个公认必遵属性是什么？ | AS_PATH、NEXT_HOP、ORIGIN。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP028 | COMMUNITY 属于哪一类路径属性？ | 可选过渡属性：可以不识别，但不识别也要继续传递。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP029 | PrefVal 属性有什么特点？ | 华为私有属性，只在本设备上有效，不传给任何邻居，选路时最先比较，越大越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP030 | LOCAL_PREF 的默认值是多少？ | 默认 100，越大越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP031 | LOCAL_PREF 会传给 EBGP 邻居吗？ | 不会，它只在 IBGP 邻居之间传递，只影响本 AS 内的出口选择。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP032 | AS_PATH 属性有什么作用？ | 记录去往目的网络经过的 AS，用于防环和选路，越短越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP033 | 路由器收到一条 AS_PATH 里含自己 AS 号的路由，会怎么处理？ | 丢弃这条路由，防止产生 AS 间环路。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP034 | ORIGIN 属性有哪三种取值？ | IGP（i）、EGP（e）、Incomplete（?），优先顺序 i > e > ?。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP035 | 用 import-route 引入 BGP 的路由，ORIGIN 属性是什么？ | Incomplete（?）。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP036 | MED 属性的作用是什么？ | 告诉邻居 AS 进入本 AS 时优选哪个入口，越小越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP037 | MED 默认在什么范围的路由之间比较？ | 只在来自同一个相邻 AS 的路由之间比较，并且只传给相邻 AS。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP038 | BGP 三个公认团体属性是什么？ | no-export、no-advertise、no-export-subconfed。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP039 | no-export 和 no-advertise 的区别是什么？ | no-export 不传出本 AS；no-advertise 不传给任何邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP040 | BGP 默认会把团体属性发给邻居吗？ | 默认不发，需要配置 peer x.x.x.x advertise-community。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP041 | BGP 选路最先比较的两个属性是什么？ | PrefVal，然后 LOCAL_PREF，两者都是越大越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP042 | BGP 选路中，PrefVal 和 LOCAL_PREF 之后比较什么？ | 本地始发的路由优先于从对等体学来的路由；本地始发中手动聚合 > 自动聚合 > network > import-route。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP043 | BGP 选路中 AS_PATH 怎么比较？ | 越短越优。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP044 | BGP 选路中，EBGP 学来的路由和 IBGP 学来的路由哪个优先？ | EBGP 学来的优先。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP045 | BGP 选路最后两条比较什么？ | 先比较 Router ID，小者优先；Router ID 相同时比较对等体地址，小者优先。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP046 | 按顺序说出 BGP 选路的前六条规则。 | PrefVal 最大 → LOCAL_PREF 最大 → 本地始发优先 → AS_PATH 最短 → ORIGIN（i > e > ?）→ MED 最小。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP047 | 路由反射器解决了什么问题？ | IBGP 水平分割要求 AS 内 IBGP 全互联，n 台设备需要 n(n-1)/2 条会话；RR 把从一个 IBGP 邻居学到的路由反射给其他 IBGP 邻居，打破这个限制。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP048 | RR 从 Client 学到路由后，会反射给谁？ | 反射给所有邻居：其他 Client、Non-Client 和 EBGP 邻居。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP049 | RR 从 Non-Client 学到路由后，会反射给谁？ | 只反射给 Client 和 EBGP 邻居，不反射给其他 Non-Client，因为 Non-Client 之间本来就是全互联的。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP050 | 路由反射器用哪两个属性防环？ | ORIGINATOR_ID 和 CLUSTER_LIST。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP051 | CLUSTER_LIST 是怎么防环的？ | 路由每经过一个集群，RR 就把自己的集群 ID 追加进列表；设备发现列表里含自己的集群 ID 就丢弃该路由。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP052 | 把一个 IBGP 邻居配置为 RR 的客户端，用什么命令？ | peer x.x.x.x reflect-client。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP053 | 修改 BGP 默认 LOCAL_PREF 的命令是什么？ | 在 BGP 视图下 default local-preference 200。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP054 | 修改 BGP 入方向路由策略后，怎样让对端重发路由？ | refresh bgp all import。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP055 | MP-BGP 扩展了什么，使 BGP 能承载 IPv6、VPN 等多种路由？ | 在 BGP 中加入了地址族字段，同一套邻居机制可以承载多种地址族的路由。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP056 | BGP 用于传递 IPv6 单播路由时通常叫什么？ | BGP4+。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP057 | BGP EVPN 主要用来解决什么问题？ | 用 MP-BGP 传递主机 MAC 和 IP 前缀的可达信息，解决数据中心大二层场景下传统二层网络难以扩展的问题，常与 VXLAN 配合使用。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP058 | BGP 传递的路由信息里包含什么？ | 去往目的网段的完整路径，也就是经过哪些 AS。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP059 | 查看 BGP 路由表用什么命令？ | display bgp routing-table。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP060 | 用 Loopback 地址建立 EBGP 邻居，需要额外配置什么？ | peer x.x.x.x ebgp-max-hop，放开 TTL 跳数限制。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP061 | IBGP 水平分割带来什么问题？ | AS 内部的 IBGP 邻居必须全互联，n 台设备需要 n(n-1)/2 条会话；可以用路由反射器解决。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
| BGP062 | LOCAL_PREF 属于哪一类路径属性？ | 公认任意属性：所有 BGP 实现都要识别，但不一定出现在每条 Update 中。 | 2026-12-26 第 2 课 BGP 笔记建卡 |
