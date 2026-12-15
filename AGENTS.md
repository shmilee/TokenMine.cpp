# AGENTS.md — 代理快速接收

> Phase 30 文档整理产物。本文件是代理接手本项目的**第一入口**：读完本页即可开工，
> 细节按「文档地图」按需加载。所有规则原文见 `docs/PROTOCOL.md`。

## 项目一句话

**TokenMine.cpp**——本地 LLM 编写的 C++ 版 Minecraft：可运行、可扩展的 3D 体素沙盒，
C++20 / SDL3 / OpenGL 3.3 core，
自研 `Result`/JSON/PNG，**内容全数据驱动**（加方块/物品/配方/Mob = JSON + 纹理，
不改核心代码），**确定性是一级要求**（无输入运行逐帧字节可复现）。

## 现状（3.x「世界扩展」期——v3.1.0 = V3-7 存档 gzip（门 191，11-04）；
v3.2.0 = V3-1 Phase A 下界门框（门 192，11-05）；v3.3.0 = V3-8 手柄
支持（门 193，11-05）；v3.4.0 = V3-1 Phase B 下界世界 + 真传送（门
194，11-05，format 30）；**v3.5.0 = V3-2/Phase C Part 1 下界内容族（门 195，11-05：5 群系 + 12
块 + 3 矿脉 + 5 装饰 + D9 空腔带修订 = 下界可航行）；**v3.6.0 = V3-4
netherite 材料链（门 196，11-05：debris→scrap→ingot→工具 2031/护甲
×1.5 刻度，零核心代码纯数据）；v3.7.0 = V3-2 Part 2 下界深化（门
197，11-05：水蒸发/音效族 11 件/magma 光 3/ambience 第 4 上下文/soul
sand walk_speed_factor 0.4 数据驱动减速，全 nether-scoped overworld
位级不变）；**v3.8.0 = V3-3 下界 mob（门 198，11-05：5 种 + neutral/
walks_on_lava 旗 + 下界生成池零新基建——Phase B 预留槽兑现）；
v3.9.0 = V3-5 建筑内容族（门 199，11-05：黏土链/石砖/苔石/15 色
陶瓦染色族/水底 sediment 生成 pass，核心仅 worldgen 4 文件）；
v3.10.0 = V3-6 世界边缘雾（门 200，11-05：填充感知 fog end，
**base19 重锚首重锚**，稳态位级恒等）；**v3.11.0 = V3-9 demo
回放（门 201，11-05：注入内核 + 编写/录制/回放三入口 + 观众只观察
双 Input 路由 = 矩阵收官）；v3.12.0 = 实机报障阴影缩尺（门
202，11-06：kMobShadowSideScale 1.5→1.0，物理 AABB 质心探针定案
不动——MC 同款）；**v3.13.0 = demo 独立 sim 版本（门 203，11-06：
仅模拟语义变更才 bump + legacy 版本指纹零迁移直放 + --demo-force +
4 demo canary）；**v3.14.0 = V3-8b 手柄习惯映射定案（门 204，11-06：
L3 蹲伏 + RT 疾跑 + B 飞行专用钮【用户三项定案，config 自定义不做】+
SDL 三大布局归一化单表 + 首个实际 sim bump 1→2）；**v3.15.0 = V3-13 死亡统计屏（门 205，11-06：致死原因行 9 措辞 + 会话统计 5 行 + 字体 +1 字形「于」428）；**v3.16.0 = V3-15 生存/表现小批（门 206，11-06：netherite 火·熔岩免疫【fire_resistant armor-only + 三抑制 + 熔岩死因覆写】+ portal 2 周期纹理 UV 滚动 + 蒸汽粒子 8×8×9 盒）；**v3.17.0 = V3-11a 创造基础（门 207，11-06：G 切换 + 存档 flag format 31 player.creative 恒写 + 全源伤害门 + 饥饿静态满 + 即挖 + 无掉落/无耐久 + 放置不消耗 + 入场飞行；sim 不 bump canary 4 demo EXACT）；**v3.18.0 = V3-11b 创造物品栏（门 208，11-06：E 面板双 tab 物品栏/背包 + 前缀搜索【SDL 文本输入首个打字面，仅创造面板期开】+ 6×4 网格滚轮翻页 + 左键满组/右键单个授予选中热栏位 + 搜索焦点数字语义 + demo author x/y 绝对位与 g 键）= 矩阵 ⬜ 项小→大推进 4/6，V3-11 创造模式全项完成；**v3.19.0 = V3-14a 爆炸机制（门 209，11-06：纯核心 scanExplosion/explosionDamage【局域强度 radius−dist 破块 + 线性衰减整读伤害 + flamable 点火】+ 块属性 blast_resistance【obsidian 3 数据存活】+ Game::explodeAt 接线 + --explode CLI seam【帧 0，--weather 孪生】+ 死因「死于爆炸」+ 字体 +2 爆/炸 430 + boom 音 64；零 format/sim 不 bump/无击退记档）= V3-14 相位 A/4**）；**v3.20.0 = V3-14b ghast（门 210，11-06：flyShoot 悬停射击分支【flying∧shootRange>0 数据门，bat cruise 位级红线】+ explode_radius/shoot_sound 数据属性【ammo 规则豁免爆炸射手 + init wav 交叉检】+ 火球 = Projectile 复用三爆炸接线【stuck 即爆/玩家接触爆/mob 扫描跳过】+ 发光立方渲染 + 内容族【声音 2 件 64→66/池 +2 总 33/atlas 166/膜物品】；**门内捕获 = V3-14a 字体码点笔误修复**【爽 U+723D→炸 U+70B8，九 glyph 重格 +1，top-512 红线 + S1 ≡ base19 字节恒等】；零 format/sim 不 bump canary 4 EXACT）= V3-14 相位 B/4**）；**v3.21.0 = V3-14c piglin 交易（门 211，11-06：barter_input 单输入 gold_ingot + barter_outputs 12 项加权表【MC 比例项目近似，netherite_scrap 1 头奖，数量 [1,64]】+ checkBarter 纯函数 init 交叉检 + tryBarter（tryMilk 范式）+ barterItem() 无状态 roll + **不激怒 = 结构性质**【零 damage 路径】+ barter.wav 67；零 format/sim 不 bump canary 4 EXACT）= V3-14 相位 C/4**）；**v3.22.0 = V3-14d strider 骑乘（门 212，11-06：rideable strict bool + Player m_carried 承载旁路【wish 锁 + move/stepUp 旁路 + integrate no-op + fall 复锚 = 落乘 1.05 落差永不坠伤】+ m_ridden + riderSteer【WASD 直控 + kRideDecel 0.9 漂停 + ambient 流契约 + collidesWithEntities opt-out = 分离 pass 不顶坐骑】+ ride pass 单收口【落乘 6 条件 + 承载 snap 背位 1.05 + steer 推送】+ tryRide（tryMilk 范式）+ Space/LeftControl 落乘【绕双击飞行窗】+ **承载 = 会话态零 format**【mob 不入档 = 唯一自洽解】+ 渲染零改动；MC 偏离 6 记档【无 saddle/WASD 直控/无水伤下沉/原地落乘/无脚步音/站姿背位】；零 format/sim 不 bump canary 4 EXACT）= V3-14 相位 D/4 全 4 相位收官**）；**v3.23.0 = V3-10a 末地维度框架 + 真传送（门 213，11-07：项目第三维度 = 下界维度基建第二次消费【end_gen 纯函数 + EndDim 12 成员镜像 + 33 分派点三值化】+ 入口 A-lite【双 stateless frame 块 + 数据谓词 end_frame/end_frame_eyed/end_portal + 5×5 水平环纯函数族 + ender_eye 物品 + 嵌眼交互 12 全 eyed 激活】+ 最小末地【120×120 台地 + 原点出口门常活 + 虚空 + 入场平台 5×5 obsidian 每次写入，偏离 MC (100,49,0)】+ 传送新函数【1:1 无 8:1 / 返程出生点床校验 / 60f 倒计时 + 900f 冷却复用 / travelPortal 原文零触碰】+ 渲染 6 点【暗紫黑 clear + 雾 8..48 + inOverworld 门族 + F3 +end + ambience 第 5 上下文 + **u_ambient/u_caveAmbient 双 floor 0.25 按维度**】+ **format 32**【dimension 词表按 format 分词 + end/end_entities 段恒写 + PITS 399 四类降级点同 commit 盘点】；块 127→131 / atlas 166→170 零移位 / item 98→99 / 声音 67→68；门内捕获 ×2【shader 无光分支只读 u_caveAmbient = 单设 u_ambient 全黑 + 场景手术丘陵埋没 = 挖深坑】；sim 不 bump canary 4 EXACT）= V3-10 相位 A/4**）；**v3.24.0 = V3-10b 末地内容族（门 214，11-07：基岩洋全维 y[0,4]【下界地板镜像，跌落死因 Void→Fall + 珍珠逃生面】+ 岛群 pass【lattice 16 p0.15 独立盐，r 5..12 顶 44..56，顶 2 层 + 下锥 2 层悬浮岛 + air-only 谓词 + 中央足迹护栏 + 跨 chunk 外扩 rMax】+ chorus 岛顶装饰【独立盐 p0.6，cross stateless + chance_drops ≈ MC，生长不做记偏离】+ biomes_end 单群系池【10d 缝】+ end_stone_bricks【2×2 配方 count 4 MC 精确】+ **末影珍珠全链 = 项目首个投掷物**【throws_teleport strict bool + 双音配对 + one-right-click 8 面互斥 + material-only + init 交叉检；挂点潜行旋转后 placeBlock 前；投掷者速度并入 + 30 b/s MC 绝对值 + 冷却 60f；Projectile 尾参 teleports + stuck 复用 → pearlLanding：catchUpDisk + 2.5 球面均匀偏移 counter 流 + hasRoomAt 上探 3 + fall 复锚消坠伤 + 落乘 + probe 全败吞没 + 无自伤【MC 5HP 偏离】+ 0.625× 青色发光立方渲染 + 2 wav 68→70】；format 32/sim 2 不变 canary 4 EXACT；门内捕获 = lattice 位切 int 截断负值【模先于转换】）= V3-10 相位 B/4**）；**v3.25.0 = V3-10c 末影人（门 215，11-07：End 首个 mob = neutral + 瞬移 + 携格【数据全旗核心零物种 switch】：注视激怒 eye_contact_range 48 = kEndFogEnd 定案【5 连续帧零流计数眨眼复位 + 全 AABB 瞄准射线 + 瞄准块 t 严格遮挡】→ 30s 窗复用 / 瞬移 interval 2-6 严格配对存在性 = 能力门【受击 100% damage 只置旗 + update 固定槽帧序钉 + 流契约 8 候选 × 3 抽 + 1 重掷 = 25 抽/尝试全败亦消耗 + 平静 ±16/±8 自位锚 / 激怒 ±8/±4 朝玩家 12 点锚项目缩放 + 候选须空旷 ∧ 16 格内有地面【下探穿固体虚空重写】+ fall 复锚 + 落点音 + 全败 swallowed 行】/ 携格 10c-lite【carries_blocks + 块 carriable 双严格旗缺省冷 + stateful carriable init 点名拒 + 集 {endstone, chorus_plant} + 摸每帧 4×3×4 dy 含脚下 x→y→z 定序 + 首格遮挡 + 放 6000 帧全局长拍 + 死亡 100% 掉所携 + 0.9× 头顶立方双 pass】/ End 池 mob_spawning_end.json 单种族 = 10a 两相位槽消费 + 掉落 pearl 0-1 + eye 0-1【生存唯一来源，10a/10b 记档闭合】+ xp 5 + 声音 70→71 仅 enderman_teleport【ambient/scream/stare/endermite/定身/跨维池后移 10d】；format 32/sim 2 不变 canary 4 EXACT / atlas 172→174 零移位 / 块 133 不变 / 门内捕获 7 坑全 PITS 407【demo 槽不回写假测量 / 火脚级重叠 / 拾格带含脚下 / 遮挡首格语义 / 下探虚空 / 截图 679×744 / 按住 LMB 挖掘】）= V3-10 相位 C/4**）；**v3.26.0 = V3-10d1 末影龙核心 + 首杀闭环（门 216，11-07：矩阵唯一真大项首相位 = 龙 boss【第 16 mob 纯数据：200 HP + 8 组数据旗 + 8 盒 8×4 双翼，核心零物种 switch】：dragonFlight 三态复用 MobState【runAi flying 分派最顶纯新分支，ghast/bat 位级红线；盘旋定心 30【门内裁决 40+pull→30】/侧移 3.5s 火球 2.5s/驻坐出口锚 咆哮→脚位吐息云 + 三起飞】+ 流契约每帧 ambient 1 抽 + 跨圈恰 2 抽【strafe 命中亦消费 u2 = 门内重构纯函数 rollDragonLapDecision】/ 水晶 = 新块非实体【6 固定槽 4 塔顶 + 2 出口 D3 非 MC 10 + 破块爆半径 3 无连锁结构性质 + 箭扫掠碎 + 治疗源晶碎反伤 10 + 晶上永久火 D9 + 普查卸载无关【门内捕获 raw getBlock 0→6 漂】】/ 龙息云 = 零物理新实体【leavesCloud 尾参缺省 false 位级红线 + dragon_breath 3HP/s 玩家-only 效果 11→12】/ **首杀闭环 = format 32 零 bump 最强形**【击败态 = 蛋块世界态 (0,54,0) + 升天 60f 飞 + 180f 悬停 + 23 orb = 22×9+2 = 200 整 + wail + 240f 延迟门；重载 = 蛋在无复生；末地 orb/云存档静默跳过偏离记档 format 33 后移 d2】/ 血条 renderUi 段【186×8 十段 + 「末影龙」字体 +3 = 433 扩展区 528/528 满 + margin 8→24 门内裁名修 + 2s 淡出】/ **--dragon-damage CLI seam**【--explode 孪生——龙战斗 demo 不可手编 = 耦合系统定案】/ 生成门 playerInEnd∧mobs∧无龙∧非蛋→60f→(0.5,58,0.5) kSaltDragon；块 133→135 / mob 15→16 / atlas 174→179 零移位 / 声音 71→75 / 效果 11→12 / 配方 113→114；门内捕获 ×8【init 交叉检顺序 / 数值累加器泄漏 / demo 存档红线 / 流送依赖锚点 / -1 哨兵 delta / 同帧 spawn+kill 死循环 / 血条 margin / CJK 边界】= PITS 408；sim 2 不 bump canary 4 EXACT）= V3-10 相位 D1/2**）；**v3.27.0 = V3-10d2 召唤与复杀（门 217，11-07：crystal_base 块旗 4 块 + requires_crystal_base = placeBlock 数据门【end_crystal 生存可放置】/ 4 出口面晶 ∧ 无蛋 ∧ 无龙 → 60f 倒计时【面晶 ±X = arena 晶算数 + ±Z worldgen 缺席；任一损失取消】→ 4 晶引爆【相邻爆波及 = MC 同爆读】+ 蛋计时清除 + 缺位塔晶回写 + 显式 60f 复生 / **败亡旗**【首杀置位重载复位——无蛋 ≠ 首访，门内捕获破蛋 60f 无召唤复生】/ 蛋 60s 会话重生【玩家破蛋 → 3600f 回写，重载复位 D7】+ 蛋 blast_resistance 3【晶爆 r3 存活】/ **复杀 XP = 8**【单 8 值 orb，D5 1/24×200；首杀 200 burst 不变】/ --dragon-damage 每生成施加 / F3 第 21 行 dragon【全英文零新字形，528/528 满区不碰】；format 32 不变全会话态 / sim 2 不 bump canary 4 EXACT；门内捕获 5 坑全 PITS 409【负 cell 中心 -N+0.5【10d1 词表负侧偏格静默修】/ 无蛋 ≠ 首访 / demo 同帧死点击 + hold 续取目标 / 旋转 dy 累计 / /tmp 路径重写】）= V3-10 相位 D2/2 全 4 相位收官**）；**v3.28.0 = V3-12a 多人设计定案（门 218，11-07：矩阵最后项 V3-12 唯一「超大」架构级首相位 = 纯文档版【v3.0.0 开启版同款，零代码零模拟面】：设计权威入仓 docs/V3-12-MULTIPLAYER-DESIGN.md【390 行实证】——**方案 1 主机权威 lockstep 定案**【项目确定性纪律 = 锁步免费午餐：demo 内核 = 客户端循环形状 + 输入中继 = Input handle* 第二消费方 + 世界传输零 worldgen 纯函数同 seed 位级】+ 时间源 = 主机广播 clamped wall dt raw f64 位【real-dt 结构性零 desync，wall 直读 2 处 simTime 化 solo 位级】+ POSIX TCP 无 net 线程 + 协议 schema【HELLO 四指纹 / FrameState ~40B / D=2 无预测 38-42ms / 30 帧状态哈希字段清单】+ Player 双别名最小方案【m_player = primaryPlayer() 354 处零改动 + 10 成员迁移 + pass 归属二分表】+ streaming 跨机 2 处修正【primary 锚 + streamPending 共享账本】；12b = v3.29.0 门 219【format 32 零 bump + sim 2 不 bump + 全 sim 覆盖】；R1-R20 / D1-D15）；**v3.28.0 = 设计稿版本 banner 3.28.0**）；**v3.29.0 = V3-12b 2 人多人 PoC（门 219，11-07：矩阵收官前最后一版 = 主机权威 lockstep 全实现【设计稿 §4 全采纳】：net/ 新目录 ~1200 行【POSIX TCP 无 net 线程 + 流重组 R16 + HELLO 四指纹握手【TM_VERSION/sim/assetFNV/simConfigHash——seed 豁免 WELCOME 权威 + render 豁免 dt 广播归一】/ FrameState 40B【mouse raw f32 零量化 R4 + Ax/Ay R8 + locked R18】/ D=2 无预测 38-42ms / 状态哈希字段清单每 30 帧双向交换 + 300f DEBUG 行】+ player 多人化重构【m_players + m_localSlot + m_player raw pointer primary 别名 354 处零改动 + PlayerSession 吸收 10 成员族 + 14 引用别名绑 session 0 ~430 处零改动 + pass 归属二分【primary 锚不动/×N 循环化全 sim 覆盖：物理/生存/效果/骑乘/珍珠/交互 17 函数/拾取磁吸三拾取/眼接触/箭扫掠/面板/教程 toast/渲染 local 化】+ per-player aim【solo 相机路径位级 / net 第一人称形 D17】+ R2 simTime 2 处 + R10 xpSeed 盐 + R9 出生点 i】+ streaming 回退门共享账本修正【盘锚经别名自动 primary】+ host/client 双循环【lockstep 屏障【主机快跑吃未发输入= 门内捕获】+ 客户端等包阻塞 + 断线移除【EOF/RST 同形：100% 掉落 solo 续跑 / 客户端见主机 EOF 全退 D2】+ CLI --listen/--connect/--script【demo 时间线第四消费方 = 确定性输入】；format 32 零 bump D13 / sim 2 不 bump canary 4 EXACT / 偏离 D1-D20【D16 净世界 fresh only + D17-D20 增补】；门内捕获 9 坑全 PITS 410【client 环槽偏 1【f150 哈希点名】/主机快跑屏障 / RST≠FIN / WM 平铺竞态 / uiScale 时序 / seed 豁免 parity / 无火种子扫描 / --new 净主机 / 起始库存 per-session】）**）；**v3.30.0 = V3-12c1 大厅/聊天/N 泛化/心跳（门 220，11-07：kNetMaxPlayers 2→8 协议形 + accept 窗 N 定形【首客 10s 阻塞 + 3s 窗 250ms 截止重试【单次静默 break = 门内捕获坑】+ WELCOME 窗后统一 flush 同 N】+ 客户端全槽体【lockstep = 每机模拟每玩家——netAddPlayer(1) 硬编码 slot 2 segfault + f0 哈希孪生门内捕获修】+ 名牌【第三人称 world→screen 投影，kFov/kNear/kFar 三常量 game_local.hpp 共享单源，本地玩家无牌】+ F3 第 22 行 players【Latin 零新字形 528/528 满区不碰，test re-pin】+ 聊天【T/Enter + frameText 活 pump 本地面 + CHAT 包 type 7 客户端→主机重广播 + 8 行环浮层 300f 淡出 + Latin only 零字形 + **打字抑制**【Input 可打印域 0x20..0x7e owner 机捕获前本地吞——typed 'e' 开面板截断消息门内捕获修】+ 表现层结构不入哈希】+ 心跳【屏障 stall **min 水印** 10s 点名移除最滞后——anyProgress 健康同伴遮死者死锁形门内捕获修】+ **E 面板中继修**【isLocal 门 = 主机玩家面板 desync f570 门内捕获根——E/ESC 边沿全玩家处理 + 窗口/声音动作 localOwner 自门】；format 32 不变 / sim 2 不 bump canary 4 EXACT / 大厅 MOTD 意念并入 V3-17 主菜单项 / 门内捕获 9 坑全 PITS 411【accept 窗单次 break / ms-s 混用 / 客户端全槽体 / E isLocal 门 / typed 'e' 截断 / Mesa 无头读回竞态 / WM 平铺几何 / 尾帧 broken pipe / 屏障 min 水印】）= V3-12c 相位 1/2**）；**v3.31.0 = V3-12c2 断线恢复 REJOIN + format 33
  players[]（门 221，11-08：format 33 players[]【root player + inventory/
  inv_grid 迁入 per-player entry，entry 0 = primary 镜像 + 三面 version
  lie + kSavePlayerCap 8】+ 末地 XP orb 持久化【end_xp_entities 恒写，
  10d1 后移复议兑现】+ REJOIN 快照【save 形 WELCOME = 磁盘档 + 会话
  计数族 {weather 5 字段含双 splitmix 流 / spawnCounter×3 /
  particleBreakCounter} + 活粒子 + per-player 会话计时器族——全
  presence-gated on-disk 不变】+ 重连流程【持久 listener + 中会话非
  阻塞 accept + startFrame 采纳 + 重连者 = 新体 D25】+ Join/Renumber
  CTRL 广播【slot 重编号】+ net 主机抑制幽灵【载多玩家档 segfault
  修】+ feedJournal 哈希 live-diff + respawn 精确 float + mob-quiet
  合同 D24【活 mob 在场 = 中会话 rejoin 点名拒收】；门内捕获八坑全
  PITS 412；2987/2987（+13）；S1 第 102 次 + canary 4 EXACT + 迁移臂
  32→33 值保真 + REJOIN 臂三向哈希 f600 逐字 + 性能 A/B 同档）=
  V3-12c 相位 2/2 全 4 相位收官·矩阵收官项**）；**v3.32.0 =
  V3-16a 扩展指导 demo 族：数据层 + scene + panel_click + pilot ④
  （门 222，11-08：demo 世界 spec 第三形 scene【committed 确定性存
  档资产 assets/demos/scenes/ 只读 = 观察红线结构根，--save 可组合】
  + **panel_click 事件**【几何无关格地址：panel/slot/button 词表严
  格 + resolver 开面板检查 + layout rect 中心当前几何孪生 + 真实
  Input closure 合成点击——uiScale/窗口任意值鲁棒；record tap 永不
  产生 = author 面独占；net --script 拒收【40B 无 panel 字段边界】；
  **sim 2 不 bump**【增量事件型 canary 4 EXACT 执法】】+ **索引数
  据层**【index.json 四轴 schema {category,seq,mode,tags,file,
  length_frames} + 5 章封闭词表【day1/build/dimension/survival/
  coop = 4+1 定案】+ init 每次 boot 全量交叉检查【文件 + strict
  load + SIM 门 + length + scene 存在，nether 池 fail-fast 传统】+
  --list-demos 独立无头旗】+ **工具链**【mk_scene.py 场景手术幂等 +
  demo_author.py Guide DSL【轴对齐行走 + 相对放置/开容器 + 逐格
  贴线挖矿】+ scenes/ beat 脚本】+ **pilot ④ 挖矿打造工具 11387f
  03:09**【砍树 5→砂 2→木板 20→工作台→木棍 8+木镐→逐格挖矿 11→
  熔炉环 8→熔砂 2 玻璃；终态钉 h0 煤 2/h2 铁 1/h4 镐 dmg 11/h5 木
  板 9/h8 玻璃 2 + 表(5,54,-7)+炉(4,54,-7) 空态 + 零实体】；2998/
  2998（+11）；S1 第 103 次【f60 ×2 ≡ base19 + 旧树三方闭环——
  base19 锚 = f60 门内定案】+ canary 4 EXACT + pilot ×2 RAW/savenorm
  + S6 五面 + 性能 A/B 同档；门内捕获 PITS 413 十九坑【f0 捕获 /
  关面板不重锁 / look 符号 / 硬编码帧重叠 / 斜行 4× / cursor 不同步
  / REG 2.5f 标定 / 放置瞄地面 / 相对放置 / 行墙挡视线 / 磁吸衰减 /
  工具态破碎时长 / 续挖穿平台 / mobs 误击耐久 / furnace 共享格三开
  态 / base19 f60 / --frames 白等 / journal 同态移除 / scene 完整性
  约束】）；**v3.33.0 = V3-16b 扩展指导 demo 族 ⑤⑥（门 223，
  11-08：day1 章节第二三支配送——内核零变更【16a scene/panel_click/
  索引全复用】纯内容 + 工具链增量：**⑤ guide_food 18262f 05:04**
  【6×4 麦田 scene【farmland 挖洞铺——同格 journal 重复点名】+
  wheat_7×8 可收 + 年轻梯度 ×16 demo 期间帧锁定生长视觉长熟】→
  逐格收割【1f tap = 恰 1 破——硬度 0 连锁坑】→ E 面板面包 ×5 →
  进食 ×2【1.6s 通道 96f】hunger 10→20 满】+ **⑥ guide_regen
  18344f 05:05**【5 格石柱 5 落差台 → 走下台 hp 20→18 → 进食 →
  **10s 门 + 2×4s 自然回血**【每半心耗 1 饥饿】hp 18→20 满】+
  工具链【**capture 2f 化** = 零 locked-mining 帧——f0 捕获 hold 尾
  部瞬破 0 硬度作物 ×3 的门内捕获根 / 旧分段 walk_polyline 死码清
  除】；终态双钉【⑤ h0 麦 1/h1 面包 3/hunger 17/田 16 熟 / ⑥ hp 20/
  hunger 13/面包 1 余】；2998/2998【内容相位零新增】+ S1 第 104 次
  + canary 4 EXACT + ⑤⑥ ×2 RAW/savenorm + 性能 A/B 同档；门内捕获
  PITS 414 四坑【f0 捕获尾部挖掘 / scene journal 同格重复 / 1f vs
  2f tap 硬度 0 连锁 + 年轻麦 f3000 全熟 / perf A/B cwd 陷阱】）
  + **v3.34.0 = V3-16c 扩展指导 demo 族 ③完整房子+床（门 224，
  11-09：guide_house 18875f 05:14 = day1 ④⑤⑥③ 全 4 支完成——床预
  制先做【夜窗时序】+ 二段墙 18 地面顶面 + 脚手架唯一 step-up 链 +
  屋顶 12 = 北行屋顶 walk/南行二段南顶面+middle x5 链面/middle 行
  室内链+南 x2/x3 门缺口列仰面【地面眼 y55.62<y56 侧底面截断 =
  PITS 415② 可行面谱】+ 4-hops 下行无坠漂 + 落点原位脚手架双挖净
  0 块 + Slept at the bed (4,54,-5) + 黎明巡视；walk_leg 尾参
  y/hold + mk_scene 容器态透传；门内捕获 PITS 415 七坑【出生点表格
  重叠静默顶 y55 全链死 / 侧底面截断 / 坠腿 W 漂 / 长 leg 损耗 / 屋
  顶 walk z stop 1cm 生死 / 容器态三处同步 / gzip 0x8b】）；
  **v3.35.0 = V3-16d 扩展指导 demo 族 ⑦皇宫（门 225，11-09：
  guide_palace 19536f 05:25 = build 章首支，**100 块 = 92 墙 + 8
  四角塔**【内圈地板 38 块 CUT 偏离记档 = 走位漂移与 1-m 格 aim
  容差根本冲突】——双层围墙 92【t1 stone_bricks + t2
  terracotta_yellow，门洞 x8/x9 双层开，地面行走绝对格 aim =
  92/92 ×4 版实证】+ 四角塔 = 垂直-only 角循环【B 单按 fly ON →
  45f 升 3.0m 精确（脚 57.0 眼 58.62——65f 眼 59.95 时 8 aim 全
  4.12-4.15m 超 kReach 4.09 = 0/8 门内捕获反解）→ aim t2 顶面
  【点在面 = 命中与眼高无关】→ B 单按 fly OFF → 0.1-m 墙线地面
  走到下一角 9/16/9-m】×4（SW→NW→NE→SE；NW→NE 走线 z-12.0 外圈
  北绕行【v9 z-10.5 北墙隧道 + v10 z-9.0 东墙隧道双门内捕获——
  内圈 z 线必撞东墙，逐线三轴核】）+ 航拍展示 2 + 结尾四面巡视
  【SE 落地即出，终姿 (8.55,54,3.8)】；飞行 toggle 全 gamepad B
  单按【creative scene = 入场飞行 PITS 416①，无墙钟窗 sim 确定】+
  dmo 后贴 demo_fly_patch【pinned gzip 字节 parity】；门内捕获
  PITS 416 十三坑【入场飞行 / 飞行 7.12 实测 / 脚手架死路 / 帧停
  诊断 + autosave 覆写 / scene inventory 严格形 / 后贴 parity /
  纯注入 / checker 名称比 / 飞行 aim 双坑 / 窗焦点臂杀手 / 走位
  漂移 fps 函数 / 走线墙隧道 / 元数核对】；2998/2998【内容相位
  零新增 + banner re-pin】+ S1 第 106 次【f60 ×2 ≡ base19】+
  canary 4 EXACT + guide_palace ×2 RAW/savenorm EXACT + 性能 A/B
  同档【终档跨树 savenorm EXACT ×2 = 结构性零成本最强形——src/
  逐文件恒等仅 banner 差】）；**v3.36.0 = V3-16e 扩展指导 demo 族
⑧材料（门 226，11-11：guide_materials 25383f 07:03 = 7 biome 床
33 标本收集族【森林/沙漠/羊毛/针叶林/矿脉 depth-1/花田/走道】+
SURVIVAL 收集面【真破格时长 + 磁吸收集 + E 面板展示 + C 第三人称
巡视】+ 内核 1 行×10 demo 恒锁定【初 3 处 + canary RAW diff 捕获
7 处【C 相机会话态 = 根】——12 处 relativeMouseMode() 审计全表】+
demo_author 向量行走模型【_walk_dd 角进入速度轴归属 + 0.66m 可
表达带】+ 分段前缀验证 11 段【用户定案 ≤30 段】；门内捕获 PITS
417 二十二坑；2998/2998【banner re-pin 1】+ S1 第 107 次【f60 ×2
≡ base19】+ canary 4×2 新≡旧二进制 RAW+savenorm EXACT +
guide_materials ×2 RAW/savenorm EXACT + 性能 A/B 同档【终档跨树
savenorm EXACT = 结构性零成本】）**；**v3.37.0 = V3-16f 扩展指导 demo 族
⑨河流（门 227，11-11：guide_river 19841f 05:30 = build 章第三支，24×15
平台 + dirt 表层 + 1-deep 密封源水池 16 + campfire LIT + SURVIVAL
bucket/torch 预置；tour = 挖河 15 + 舀水 1 + 倒水 W + 观西梯度 +
舀水 2 + 倒水 E + 观东梯度 + 火把 (14,54,-5) 水火对比 + 游泳横渡
【probe v3 pin 实测落点 (0.65,54,-6.16)】+ E 面板 15 泥土 + 第三人
称双线巡视；终态钉 对称 V 沟形 + 池 14 源 2 痕 + campfire_
extinguished + 零实体；零内核【16a 全复用】+ mk_scene
fluids/campfires 两 strict 面 + 14 段前缀验证；门内捕获 PITS 418 十
六坑【mid-coast jog 漂移放大器两实例 + 游泳入口末腿同轴修 + 池穿列
落水 + finished 模拟冻结 dwell 240 + campfire 侧面邻格挖 + y54 穿越
点落格】；2998/2998【banner re-pin 1】+ S1 第 108 次【f60 ×2 ≡
base19】+ canary 4×2 新≡旧二进制 RAW+savenorm EXACT + guide_river ×2
RAW/savenorm EXACT + 性能 A/B 同档【终档跨树 savenorm EXACT = 结构
性零成本】）**；**v3.38.0 = V3-16g 扩展指导 demo 族 ⑩完整黑夜
历险（门 228，11-12：guide_night 18301f 05:05 = survival 章首支，
40×26 平台 + time 0.55 入夜 + SURVIVAL + seed 7【seedhunt 8 粒：首批
4 = sheep/chicken/chicken/zombie f150 唯一 hostile，无 skeleton
wither/无 spider kite 账本】+ 预置 planks 9/coal 1/flint 2/feather
2；tour = P0 开场 → kite NE 造 table → SE 停扎最小 combat kit
【table (38,54,-2) + sticks + bow（P=g5）+ arrows×1】→ **弓箭
combat**【N 走到 (38.5,-14) 7-m，4 箭 full-draw 站射击杀 zombie
f3524——**弓 = 短程 v²/g 11.25-m**，箭 release 发射按 release 帧
aim + hold=100 满力 + 弹道 lead + knockback 定点 5 轮迭代】→ 回 SE
造余 kit【select 非弓再开容器】→ **火把环 ×4**【先走到点再放】→
黑夜巡视【C 第三人称 + E 面板展示】→ 黎明 face E（t0.058）；终态
钉 hp20 存活 + stick 2/bow(dur380)/arrow 4 + 4 火把 + table +
entities 0【掉落 120s 消散】；零内核【16a 全复用】+ arrow_sim/
aim_from_log 弓箭弹道 aim pin 探针族 + 8 段前缀验证；门内捕获 PITS
419 八坑；2998/2998【banner re-pin 1】+ S1 第 109 次【f60 ×2 ≡
base19】+ canary 4×2 新≡旧二进制 RAW+savenorm EXACT + guide_night ×2
RAW(169498 B)/savenorm EXACT + 性能 A/B 同档【changesApplied 9/3/1
vs 9/2/1，终档跨树 savenorm EXACT = 结构性零成本】）**；**v3.39.0 =
V3-16h① 扩展指导 demo 族 ①搭建下界传送门 + 去下界（门 229，11-12：
guide_nether 10865f 03:01 = dimension 章首支，16h 拆两版①下界门/②末影
龙；12×11 平台正午 SURVIVAL + 预置 flint_and_steel h0 + obsidian 4×5
帧【14 ring 格 z=-4 未点燃】；tour = P0 开场 → 点火【aim 底行顶面
(5.5,55,-3.5) 朝内面 → "Portal activated at (5,54,-4) (4x5)"】→ 站入
60-f 传送【"Traveled to nether at (1,55,-1) from (5,55,-4)" 8:1 映射落
生成帧底中心】→ 下 frame 到 nether 地面 y53【2-m 落无坠伤】→ 观下界
【walk 回路 + C 第三人称 sweep ×3：玄武岩柱 + 熔岩海 + 红天 + 生成
portal】→ 收束（player 下界 (0.97,53,2.87) hp20）；**返程不做**【下界
生成 portal 返程 = 900-f 冷却 + 2-m 上台帧难 + auto-re-travel 乒乓，②
走 end exit 更自然】；零内核【V3-1 Phase B 基建全复用】+ 传送后 author
track 手动 re-anchor；门内捕获 PITS 420 四坑【点火 aim 底行顶面/传送
后 track 失效/返程乒乓 = 下 frame 规避/frame 悬空 2-m】；2998/2998
【banner re-pin 1】+ S1 第 110 次【f60 ×2 ≡ base19】+ canary 4×2 新≡旧
二进制 RAW+savenorm EXACT + guide_nether ×2 RAW/savenorm EXACT + 性能
A/B 同档【终档跨树 savenorm EXACT = 结构性零成本】）**；**v3.40.0 = V3-16h② 扩展指导 demo 族 ②打末影龙（门 230，11-12：guide_dragon 15214f 04:13 = dimension 章第二支 = **V3-16 10 主题全完成**，16h 拆两版收官；12×12 平台正午 SURVIVAL mobs ON + 预置 ender_eye 12 + ender_pearl 1 + netherite 甲 4【RMB 即穿 80% 减伤 6→1.2/击】+ end_portal_frame 环 12 格【survival 不可得预置】；tour = 装备 → 嵌 12 眼【GOOD cell (6,4) 末位 PITS 421】→ 传送【Traveled to end (40,53,0)】→ dragon --dragon-damage 200 同帧杀 + 仪式【egg (0,54,0) + 23 orb + ascension】→ **珍珠 28° 弧 40-m 一掷**【flat 仅 12-m，pearl teleport (1.89,54.69,-4.30)】→ 入 center【出口门环 = 1-block 实心墙 step-up/down】→ 破 2 出口水晶【f1960/f2019 explode r3 爆坑 28 格；tower 晶 off-route CUT】→ 观蛋【egg 完好 = 站位眼位离 egg box ≥1-m】→ 等 900-f 冷却 → 返程 exit portal【落 (0.5,54,0.5)】→ 观点亮门；终态钉 hp20 / xp 92【12 早落 orb 穿未载 chunk 沉基岩洋 y5 持久 = streaming 时序偏离】/ 甲 4 件各 6.5 损 / inv 空 / lit 9/9 + eyed 12/12；**--dragon-damage 200 必带**；零内核【V3-10a-d + V3-10b + SURV-1 基建全复用】+ pearl 轨迹探针族；门内捕获 PITS 422 八坑【视图 re-anchor yaw+位置 / 珍珠仰角 40-m / 珍珠穿晶 shatter 吞 / egg t0 挖 / chunk 载竞 / step 漂移 0.5-m / rim 大 yaw miss / 环 1-block 墙】；2998/2998【banner re-pin 1】+ S1 第 111 次【f60 ×2 ≡ base19】+ canary 4×2 新≡旧二进制（tm_v339 v3.39.0）RAW+savenorm EXACT + guide_dragon ×2 RAW/savenorm EXACT + 性能 A/B 同档【upd med 0.523/0.576/0.565 vs 0.527/0.583/0.557，终档跨树 savenorm EXACT = 结构性零成本】）**；**v3.41.0 = V3-19
死亡屏计时（门 231，11-12：11-08 用户报障「死亡界面存活时间不停增加」
= 表现层 3 点修零 format——根因 存活行活读 m_frameCount（死亡后世界
模拟照跑）；修 = PlayerSession + deathFrame 快照【-1 回落 = 旧活读位
级】+ 转移块 deathCount++ 旁钉帧 + 死亡屏读改快照
Player::survivalStatsLine 纯函数【deathCauseLine 孪生——cause 行读
DAMAGE INFO 此行读 FRAME】；**死亡屏两帧臂**【8×8 平台 y84 坠死 f≈97
无输入确定性 + day_length 1e7 冻日：新树 f254 vs f434 存活行 crop
AE=0 冻结 vs 旧树 tm_v340 同臂 AE 43/42 px 爬升复现【「4 秒→7 秒→
10 秒」秒位字形差 = TDD 前置】】；2999/2999（+1）+ S1 第 112 次【f60
×2 ≡ base19——死亡屏只在死时画锚零像素】+ canary 4×2 新≡旧 RAW+
savenorm EXACT + 性能 A/B 同档 + PITS 423 两坑【行 y 名义位 ≠ 渲染
bbox scale-2.0 标题行步下推 / 两帧臂日冻结 day_length 1e7】）**；**v3.42.0 = V3-18 存档扩展名（门 232，11-12：11-08 用户诉求「.json 扩展名体现不出压缩后的 json」——零 format / 零像素：slotWritePath/slotReadPath 路径族【.json.gz 新写 + 两级探测零迁移】+ 管理面双扩展名 + scene 资产 11 个随改 .json.gz + demoSceneReadPath 参数化单源；3005/3005（+6）+ S1 第 113 次【WM 平铺漂移 = config 请求锚几何 679×744 钉死 PITS 424④】+ canary 4×2 新≡旧 RAW+savenorm EXACT + 迁移臂 + scene 臂 + 性能 A/B 同档；PITS 424 四坑）**；**v3.43.0 = V3-17a 主菜单系统：标题页 + 教学入口
（门 233，11-12：11-07 用户实机诉求首相位——交互 boot 进主菜单 = 第 4 循环
runMenuLoop【window+renderer+UI 资产后 buildScene 前】+ renderMenu【clear +
UiBatch only 禁 render/renderUi 世界未建；原语 = renderUi 拷贝原文零触碰】；
标题页 = logo + 版本行 + 单人/多人/设置/教学/退出【hover + click/Enter +
ESC；零新 GameKey】；**单人 = 直接 fresh world-start（--new 形）——click
臂 单人≡--new savenorm EXACT = 菜单零模拟贡献最强形**；多人/设置 = stub
17b/17d；**教学 stub = kDemoCategories 5 章标题**（两级 = 17c）；
menuEnabled 五形绕开【demo/net/script/--new/管理旗 = 结构免疫根】；
buildUiAssets 幂等提取【buildScene 头：ui shader+font+双 scale】；菜单
退出 save 写跳过【槽不创建断言】；**字体 +21**【人设教学返主距气声缩
窗联创继第大维远征历协】= 代码点序插入 + 后缀 +1..+21 重格【侦察
「尾部追加」否决 = lower_bound 有序不变量 PITS 425③】+ atlas 2112→
2208【region 528/528 满 V3-10d 起】+ top-512 红线 131072 px 恒等 +
font.png FNV re-pin 9d0c9e32976679ff；**S1 重锚 base20**【f60 无输入 =
标题 21900 B——菜单无输入纯函数 ×2 逐字节 + defined mouse face
(10,10) no-hover warp 纪律 PITS 425②】；3010/3010（+5 菜单族）+ canary
4×2 新≡旧（tm_v342 v3.42.0）树内 RAW + savenorm EXACT + 跨树 RAW =
字体 v-UV 重缩放文本边缘白名单【92-118 px 0.01% 逐 px 审计 100% 文本
边缘 + 零世界像素 PITS 425④，17b 起恢复 EXACT】+ 性能 A/B 同档
【changesApplied 9/3/1 逐位 ×2 + 终档跨树 savenorm EXACT】；PITS 425
四坑【beginFrame drawable 双坐标系 / hover 鼠标位置依赖 / 字体尾部追加
否决 / atlas v-UV 重缩放】）**；**v3.44.0 = V3-17b 主菜单：设置页
（门 234，11-12：BACKLOG 规格 config 表单化编辑——设置页 8 行表单
【视图距离 4..64 ±4 / 白天长度 60..86400s ±60 / 天气 toggle / 声音
0..10/10 / 界面缩放 1.0..4.0x ±0.5 / 全屏 toggle / 窗口宽高 ±64】+
保存钮 + hint；**零文本输入**（stepper/toggle，SDL 文本面不碰）+ ESC
返回 / Enter 保存；纯布局+状态机 test 孪生（gate 点击同源公式）；
**ui.scale = 唯一运行时生效面**（m_uiScale 每帧读 = 菜单 reflow 活体
证明，世界启动同值；其余 = 世界启动/下次启动生效）；**写回 = 既存
未用 Config::save**（保存 confirm 后整档 dump——std::map 键序字母
归一记录偏离，值全保 = 未动键存活；整值出整数）；**字体 +3 屏宽项**
= 代码点序插入 + 后缀重格，**atlas 2208 不增长**【69 行 headroom
承接 max cell 551】= v-UV 不变 → 门 233 跨树文本边缘白名单**不复
发**【canary 跨树 RAW 恢复 EXACT ×4 = PITS 425④ 一次性门面实证】；
3012/3012（+2）+ S1 base20 重锚【×2 逐字节 + 旧锚 diff 95 px 单行
= 版本行有界断言——PITS 426② 菜单期 S1 逐版重锚】+ 设置臂【天气关
+ 缩放 2.0 LIVE reflow + 保存 @2.0 几何：写回断言 PASS + a3 臂 scale
2.0 标题 ×2 RAW EXACT】+ canary 4×2 新≡旧（tm_v343）树内 RAW +
savenorm + 跨树 RAW EXACT ×4 + 性能 A/B 同档【median 交错 +
changesApplied 9/3/1 逐位 + 终档跨树 savenorm EXACT】；PITS 426 两
坑【value 列中心叠字 / 标题版本串】）**；**v3.45.0 = V3-17c 主菜单：登陆页 + 教学两级
（门 235，11-12：BACKLOG 规格③④——标题→单人 = Login 页【300×40 输入框 +
（可选）hint + 开始/返回；**文本输入生命周期 m_textInputOn 页入开/页出关**
【SDL_StartTextInput 仅登陆期开 = 创造搜索/聊天先例】+ frameText/
frameBackspace + latinOnly + 12 cap + m_menuName 默认 player **会话态零
format**】；**教学两级**【tier1 5 章 +「· N 个」计数 = init 缓存 m_demo-
Index 零额外 IO / tier2 章内 demo name·mm:ss【.dmo 剥除 + scale 1.0 防
溢出——门内截图冒烟捕获】+ coop 需联机 badge + **coop 拒收**【mode 检
查 = net×demo 互斥同款】】；**菜单驱动 demo = startDemoFromMenu**【main
.cpp --demo parse 复刻：loadDemoFile 严格永不 force + spec→args +
**applyDemoArgs = init --demo 块原文提取共用单源**】→ menuExit 2 →
buildScene → runDemoReplay = CLI 位级孪生；mm:ss = --list-demos 逐字
公式【非 ceil——初稿不符门内捕获】；hover 从 uiMouse 逐帧派生【m_menu-
Hovered 移除】；**零字体**【词表全在 457 表——8 缺字措辞规避】；3017/
3017（+5 菜单族 + banner re-pin 1）+ S1 重锚 base20 = v3.45.0 标题
【×2 逐字节 + 旧锚 diff 101 px 单行版本行有界 + 槽不创建】+ 登陆臂
【6×BackSpace 清默认 + type gate：日志 name 'gate' = 双文本通路权威 +
存档 ≡ --new savenorm EXACT】+ 教学臂【菜单 ×2 savenorm+RAW EXACT +
**菜单 ≡ CLI --demo savenorm EXACT = 位级孪生最强形**】+ coop 空章截
图 + canary 4×2 新≡旧（tm_v344）跨树 RAW EXACT ×4【零字体门面延续】+
性能 A/B 同档【median 交错 + changesApplied 9/3/1 vs 9/2/1 + 终档跨树
savenorm EXACT】；PITS 427 四坑【背景构建竞态旧日志假信号 / tier-2 长
文件名溢出 / mm:ss 逐字公式 / 清默认名计数 6 非 4】）**；**v3.46.0 = V3-17d 主菜单：多人页 + MOTD
（门 236，11-12：V3-17 全 4 相位收官 = **3.x 矩阵收官项**——多人页【名字共享
m_menuName（文本输入生命周期扩至 Login/Multiplayer/Join，每页单字段隐式
焦点）+ 创建游戏/加入游戏】+ 加入子页【host:port 字段 + menuParseHost-
Port 纯函数【7 合法/10 拒收 test 钉】+ 拒收行】；**netClientStart/netPost-
Scene = init --connect/--listen 块原文提取**【CLI 位级不变，菜单 run()
menuExit 3/4 共用——17c applyDemoArgs 范式】；**WELCOME +hostName +motd**
【str8 ≤12 空 = CLI 旧形 "host" 回落 / str16 ≤ kNetMotdMax 64；混版 =
HELLO TM_VERSION 指纹先拒 → schema 增长兼容性免费】；MOTD = config
net.motd 默认 "TokenMine.cpp"【键缺省不写用户 config P32】→ 客户端世界
建成后**首聊行** displayChat(0, motd) + 日志点名【12c1 大厅 MOTD 意念
最小形——服务器列表 ping 不做记偏离；表现层不入哈希 12c1 D21 先例】；
名字消费 m_menuNetActive 门【CLI --connect 恒 "client" / --listen 恒
"host" = 位级红线】+ kNetDefaultPort 5555 具名【菜单主机默认端口，
CLI --listen 显式面不变】+ **R7 菜单面守卫**【writeSave 收口 +
connectHost.empty()——菜单加入运行时设 connectHost 绕过 argv 拒收
= 客机写档可覆主机槽，门内定案捕获 PITS 428②】；menuStub* 死码 +
2 单测清除（17d 实面取代）；**零字体**（创建/游戏/加入全在 457 表）；3021/3021（+4：Multiplayer 2 + Join 3 + Welcome codec 1，Stub 2 删净）+ S1 重锚 base20 = v3.46.0 标题【×2 逐字节 + 版本行有界】+ 登陆臂回归 ≡ --new savenorm EXACT + **网络臂 A/B/D 三形×2**【A 菜单主机 hgate + CLI 客：WELCOME hostName → 客机 net chat[hgate] 首聊行 + 主机 client 'client' joined + hash f300/f600 逐字 / B CLI 主机 + 菜单客机 cgate：HELLO 名 + 旧形 "host" 回落 + 主机 save savenorm×2 / D 纯 CLI：legacy host/client + 默认 MOTD + hash 逐字】+ canary 4×2 新≡旧（tm_v345）跨树 RAW EXACT ×4【零字体门面延续】+ 性能 A/B 同档【new upd med 0.607/0.599/0.599 vs old 0.591/0.597/0.584 median 同档 + render/swap 同档 + changesApplied 9/3/1 vs 9/2/1【win2 = real-dt 域先例】】；PITS 428 四坑【WM 二窗互杀方向定式 / R7 菜单面守卫 / 60fps 帧预算 700 / xdotool 名搜索污染三路冗余】）**；**v3.47.0 = V3-20 用户实机诉求批：demo 中文标题 + 菜单全景背景 + 戏字 + 主机无限等待（门 237，11-13：11-12 用户实机 4 条反馈——①教学二级英文 = index.json 每条目 +title 可选字段【absent = 文件名回落；10 条中文：挖矿打造工具/种植与进食/受伤与回血/房子与床/建造皇宫/材料收集/引水成河/黑夜历险/下界传送门/末影龙讨伐】+ **字形安全 fail-fast**【title 每码点 = ASCII 可打印或 kCjkGlyphs 成员，否则 init 命名拒收 U+XXXX——「创建游？」的门盲点反转为输入纪律：缺字不静默回退问号】；②菜单黑屏 = **全景背景**【`--panorama <out>` CLI seam：config 种子 fresh 世界 + 40 帧 fixed-dt update 预热【地形网格在流送集成，render-only = 纯天空】+ 出生点瞭望 +18 俯 0.30 rad + 8 向 640×360 拼接 5120×360 闭环环带【×2 字节恒等 = 确定性生成器】+ committed 资产 704 KB；renderMenu 延迟加载【仅菜单路径零成本】+ **cover-fit UV**【非等比拉伸 = 树木拉尖捕获】+ 帧锁定慢速平移【m_menuFrame 纯函数 = ×2 RAW；闭环 = GL_REPEAT 无缝】+ 0.55 冷暗面纱；render() +withUi 参数【缺省 true 位级】+ takeScreenshot 重构 readFrontBuffer；缺失 = warn + 旧纯色回落】；③「创建游？」= **字体 +12**【戏植血房宫皇城河黑传送讨——戏 U+620F 实证缺失 = 门 236 文档误记；atlas 2208→2272 71 行 + 后缀重格 + top-512 红线恒等 + FNV re-pin 5062bdace4d01da3 = 跨树文本边缘白名单一次性门面】；④主机 10s 超时 = **首客无限等待**【250ms 轮询 + 1s 重渲染节拍【等待期窗口显示天空+HUD——黑窗改善】+ 10s 心跳日志 + ESC/关窗命名取消【输入泵】；附加客 3s 窗不变；模拟冻结 = fresh WELCOME 零字节权威不变】；3022/3022（+1 IndexTitleParse 6 面）+ S1 重锚 base20 = v3.47.0 全景标题【×2 逐字节 + 100% 背景 diff = 用户诉求论证 + 槽不创建 → 111279 B】+ 全景臂【×2 字节恒等 + ≡ committed】+ 标题臂 + S6 缺字形拒收 + 菜单页 ×2 RAW【多人戏修复 + 教学中文标题】+ 等待臂【13s 延迟连接 ×2：心跳 + net chat[wgate] + 宿主档 savenorm EXACT @700f【火稳态帧纪律 PITS 429⑤】】+ canary 4×2 新≡旧（tm_v346）跨树 RAW = 文本边缘白名单【144-187 px 0.02% 审计 100%】+ 性能 A/B 同档【median 交错 + changesApplied 9/3/1 逐位 + 终档跨树 savenorm EXACT】；PITS 429 五坑【新菜单页须截图断言门盲点 / 全景两预热 / cover-fit / CJK 列宽 / net 臂火稳态帧 700f】）；**v3.48.0 = V3-21 用户实机诉求批 2：全景接缝 + 菜单 demo 返回（门 238，11-13：11-13 用户实机 2 条反馈——①全景接缝【kPanoramaFovDegrees = 360/8 tile 精确：根因 = 70°×8 = 560° wrap 200° 跳变；render FOV 覆写面 m_panoramaFovDegrees【-1 = 70° 位级】+ effectiveRenderFov 投影/天空像素双消费点；资产再生 384 KB ×2 字节恒等 + ≡ committed】②菜单 demo Q 返回教学菜单【进程干净 re-exec ~2s 重载形——架构裁决：就地重建世界 = 无先例大重构超诉求批；--menu-open <page> 封闭词表深链 seam【九形 bypass 旗互斥拒收】+ m_menuDemoReturn/m_demoQuitByAudienceKey 双旗【窗口关闭 = 进程退出形不变 + CLI --demo Q 位级红线】+ execRestartToMenu【池 drain → 音频 → 窗口/SDL → execv /proc/self/exe；save/record 跳过 = 观察红线】】；3023/3023（+1 MenuOpenTest 10 面）+ S1 重锚 base20 = 全景标题 47961 B【×2 逐字节 + 全背景 diff 37.4% 诉求论证 + 槽不创建】+ 接缝臂【tile 边界 mean-abs-diff max 28.1 ≤ 40 PASS】+ menu-open 臂 ×2 RAW + S6 两面 rc 2 + demo 返回臂 ×2【finished 轮询 + Q + banner ×2 + 日志链路】+ canary 4×2 跨树 RAW EXACT ×4【零字体门面终结，PITS 425④ 不复发】+ 性能 A/B 同档【median 同档 + changesApplied 9/3/1 逐位 + 终档跨树 savenorm EXACT】；PITS 430 三坑【tile 精确 / demo pacing = 录制机 dt / re-exec banner 计数 + 活捕 ≠ 帧锁定】）；**v3.49.0 = V3-21 续 全景读回滞后修复（门 239，11-13：用户 v3.48.0 复验报接缝仍在 + 诊断「两边树木被截断」= 门 238 环带角度覆盖缺口——项目零 glReadBuffer 调用【默认读缓冲 = GL_BACK】+ 旧序 render→swap→read = 8 tile 逐帧滞后：tile 1 == tile 0 像素恒等 + 新 tile5/6 == 旧 tile6/7 位级 0.0 实证 = [v0][v0][v1]…[v6] **view 7 的 45° 缺失**【×2 恒等 + 列差接缝带双双抓不到 = 门盲点族】；修 = **读回时序 render→read→swap**【swap 前读后缓冲 = 刚画完的帧，呈现竞态出捕获面；takeScreenshot swap 后「落后一帧」既有语义 PITS 391② 独立不动】+ readFrontBuffer 头注释如实化 + in-code 相邻 tile 恒等 WARN 腰带 + **门臂新增角度覆盖断言**【相邻 tile 必异 mean abs < 0.01 判 FAIL——环带类资产须断言覆盖不止连续性】+ 资产再生 401 KB【tile 0 位级不变，tiles 1–7 前移一格】；3023/3023【banner re-pin 1】+ 覆盖臂【tile 差 8.06/13.50/15.59/9.82/3.68/2.04/3.23 全 > 0.01 + wrap 对 4.64 = 正常场景梯度】+ S1 重锚 base20 = 全景标题 47967 B【旧锚 diff 73 px 版本行有界】+ 全景臂 ×2 恒等 + ≡ committed + menu-open 臂 ×2 RAW + S6 两面 rc 2 + canary 4×2 新≡旧（tm_v348）跨树 RAW EXACT ×4【demo 路径位级——改面仅 --panorama 捕获序】+ 性能 A/B 同档【median 交错 + changesApplied 9/3/1 逐位 + 终档跨树 savenorm EXACT】；PITS 431 两坑【swap 后读 = 上一帧 / 门的视觉验证须到内容完整性】）；**v3.50.0 = V3-22 用户实机诉求批 3：全景定格布景【周期性 + 全内容】+ 菜单键盘操作（门 240，11-13：用户复验报「接缝还在，草地树木都对不上，存在割裂——要周期性的，像无穷无尽的场景；草地树木天空云朵齐全 + 动物 + 主人公 + 末影龙 + 离得远一点拍」+ 菜单键盘方向键/WASD/Enter——**①周期性 = 45° 水平 FOV 真正 tile 精确**【v3.48 把 45° 喂给 Mat4::perspective 垂直首参 = 实际水平 72.7° × 8 = 581.8° 每向重叠 27.7° = 每个拼接处场景回跳割裂【门 238/239 绝对值接缝带双漏】；修 = kPanoramaHfovDegrees 水平具名 + effectiveRenderVFovDegrees 垂直孪生换算【2·atan(tan(h/2)·H/W)】+ 帧几何 +30 高度 / pitch −4.6°【帧顶 +8.5° 天空带 + 帧底 −17.7° 近地带】；接缝断言改边界梯度 vs tile 内参考比 ≤2x——27.7° 回跳 = 5x+ 执法带】②**定格布景**【committed scene panorama.json.gz：mk_scene ring 面 ±48 chunk 列强制生成【radius = chunk 单位——初稿按块 = 3 chunk 小贴片捕获】= 雾端 768 块地平线 + --panorama-scene seam【单独 = 命名拒收】+ **同步列烘焙 meshLoadedColumns**【静止相机不扩流送——5000 帧预热 6 分钟零网格捕获 + loadedColumns 镜像 ≠ 世界 chunk map——49-of-9400 捕获：世界权威枚举 + 镜像回填 + MeshJob 本体逐字主线程化】+ 帧 0 程序布景【**Steve = 第二玩家**（netAddPlayer(1) solo 直调 + local body 第一人称 skip = 非 local 才绘）/ 动物群 4 只【sheep/cow/pig/chicken——池锚 primary 正下方 −90° 出帧捕获 → 可见中距须程序布景 + surfaceHeight+1 无坠 + 黄金比例盐】/ 龙无回调静默飞行【spawnDragon overworld 孪生——shoot/breath/growl 守卫 no-op + 锚定相机【feet 相对初稿出帧捕获】东偏 150 高 15 = 仰角 4.8-7.1° 天空带】+ 300f 帧锁定布景预热；进程一次性永不入档】+ 资产 2.8 MB ×2 字节恒等】③**菜单键盘 = 统一 m_menuSel**【4 新方向键 GameKey【G 后插入 FlyToggle 保尾；玩法零消费方 = demo/net/sim 位级根】+ menuMoveSel 纯函数【wrap + 首按进入 + clamp】+ 鼠标 hover 同步 + 页/tier 切重置 -1【零像素腰带 S1 锚】+ 六页 sel 渲染 + Settings Left/Right = Dec/Inc/Toggle 行调节 + Tutorial tier1 Enter/Right 进章 / tier2 Left 回章 + Login/Multiplayer/Join Enter 激活 sel【既有 Enter 语义全保留】+ **WASD 文本期门控 / 方向键恒可用**【打字 'w' 不移动】；click 面 = hover 原样鼠标路径位级】；3028/3028（+5 MenuKeyboardTest + banner re-pin 1）+ S1 重锚 base20 = 布景标题 247705 B【×2 逐字节 + 旧锚 diff 72.7% 全背景 + 槽不创建】+ 周期臂【边界梯度 max 15.1 vs 参考 8.7 = 1.7x ≤ 2x PASS + 覆盖臂 + 内容带【顶天空蓝/底绿 + 龙 24×11 px 剪影扫描实证】】+ 键盘臂 ×4 ×2 RAW【**s s Enter = Down×2 Enter 像素恒等**】+ menu-open 臂回归 + S6 三面 rc 2 + canary 4×2 新≡旧（tm_v349）跨树 RAW EXACT ×4 + 性能 A/B 同档【new upd med 0.392/0.579/0.598 vs old 0.622/0.644/0.653 + changesApplied 9/2/1 逐位 + 终档跨树 savenorm EXACT】；PITS 432 五坑【FOV 轴 / 静止流送 / 镜像 / 单位 / 锚定】）；**v3.51.0 = V3-23 用户实机诉求续：全景 overlap 混合带（周期性结构根除）+ 选中高亮加强（门 241，11-13：用户第三轮反馈——①「平移一整圈接缝仍看得出，生成时就考虑周期性，最左最右要接起来」②「选中项只是透明变了，不够明显」；**①诊断三步**【45° 水平 tile 精确（v3.50）后残差 = tile 边缘列视锥裁剪 AA → overlap 捕获：每向渲染 48°【kPanoramaHfovRenderDegrees = 45+2×1.5°】取中央 600 px【keep = 640·45/48 整除 static_assert 钉】strip 4800×360 每列来自视锥内部；仍可读 = **亚像素相位**【同边界射线两 tile 像素网格落点差半列，硬边缘读成 1px 台阶——yaw minimax 旋转调参两连否决：成本符号反【64 百分位复现】+ 前景视差破循环平移模型【28.2° 实渲反升 88】= 全方位高对比场景方位调不出】→ 结构解 = **kPanoramaBlendHalf 12 的 24 列边界混合带**【strip 原列 × 邻 tile 同射线渲染线性混合，α 端点 0/1 = C0：同相机同射线仅差相位，混合 = 硬边台阶成真抗锯齿斜坡，软区 no-op——任何场景/种子/边界方位结构无缝，零调参】+ **spine belt 门断言**【8 边界列对 ≤ 1.5× 邻域 ±15 列中位数——局部尖峰带，绝对百分位是假 FAIL 源】；wrap 区剖面 5-9 全平实证】②**选中高亮**【白条 α 0.12→0.30 + 3px 橙色左缘竖条——addHoverBar 单点六页全生效，零字体】；3028/3028【banner re-pin 1 零新增】+ S1 重锚 base20 = v3.51.0 混合带标题 247594 B【×2 逐字节 + 槽不创建】+ 周期臂【spine belt 8/8 PASS——边界对 7.2/6.2/9.3/9.0/7.0/8.8/6.8/7.7 全 = 邻域中位水平，v3.50 的 wrap 88 百分位硬边消失 + ×2 恒等 + ≡ committed 2676910 B + 覆盖臂相邻 tile 必异】+ 键盘臂 ×3 ×2 RAW【新高亮 re-pin】+ menu-open 回归 + S6 三面 rc 2 + canary 4×2 新≡旧（tm_v350）跨树 RAW EXACT ×4【菜单面冷】+ 性能 A/B 同档【new upd med 0.674/0.740/0.673 vs old 0.766/0.788/0.678 交错 + changesApplied 9/2/1 逐位 + 终档跨树 savenorm EXACT = 混合带仅生成期 CPU】；PITS 433 两坑【亚像素相位缝 + 旋转调参两连否决】）；**v3.52.0 = V3-24 4.0 预发布 demo 检查：guide_mining 重拍试点 + 检查缝 + demo 相机双修（门 242，11-20/24：用户实机诉求批——①「demo 等待时间没意义，要一直做事直到任务完成」②「旋转一卡一卡」③「视角切换突兀」④「按 C/转镜头后旋转奇怪」+ 面板错误日志 f4528 族；**①重拍纪律**【空闲审计 >3s 静帧 = FAIL 线；mining 3:09→3:01 最大静帧 22.5s→2.7s：砂 2 串行熔→单炉单砂【场景字节手术——fire real-dt 面无法字节再生 PITS 437】+ 结尾 15s 站桩→3s + 熔炼 10s 全程填充【缓扫炉火+开炉看进度+10s 取玻璃】；批量 9 支 = 试点验收后推行】②**平滑纪律**【sweep 12 步楼梯→50 步【每 3 帧 4–8px】+ DSL look_gradual/face_gradual 两档【动作重瞄 0.15–0.6s / 编排转身 0.5–1.5s——单一档初稿矿排 11×90° 重瞄全撑 1.5s = 3:26 膨胀门内捕获】；v3.36 行走模型漂移 → 旧脚本 4 waypoint 重拟合 PITS 436】③**检查缝**【--screenshot-every <N> <dir>【一次全跑出全部 beat，11 遍/支→3 遍】+ --demo-speed <0.5|1|2>【观众滚轮 CLI 孪生 pacing-only；2× vsync-on 不提速 = 60fps 封顶，真提速 = vsync off 热循环】+ S6 六面 rc 2】④**demo 相机双修**【A 观众 C 移除 + 真轨道：观众 C 与录制 C 共写 m_cameraMode + **aimForward REPLAY 分支 ThirdFront 前视翻转 = 观众 C#2 把注入交互射线翻转 180°** → 容器 RMB 落空级联【用户 f4528 三条，T2 复现首错同帧 41 条】；真轨道 = 绝对角首次输入连续初始化【base+offset 相对式 = 玩家转身带转用户相机「旋转奇怪」根】；双 Input 隔离实证无泄漏【W-only/mouse-only/无输入 三跑 f4000 存档全同】B **热循环墙钟双击窗**：2×/vsync-off 把 dmo 50f 同槽左键对压 0.2s < 0.3s 收集窗 = 8 格环配方静默腐化【单格配方结果等价幸存——P5 活 P10 死】→ REPLAY 双击收集窗 + Space 飞窗改读 m_simTime【T1 复现修前 9 错】PITS 434/435】；3028/3028【banner re-pin 1 零新增】+ S1 菜单重锚 base20 = v3.52.0 标题 247610 B【config_s1 679×744 重建 + ×2 逐字节 + 槽不创建】+ mining 重拍臂【author ×2 恒等 + S1×2 RAW+savenorm EXACT + S2 终态钉 ALL PASS【h0 煤2/h2 铁1/h3 棍3/h4 镐 dmg11/h5 板9/h8 玻璃1/表+炉空/实体0/time 0.4025】+ 空闲审计 max 2.7s PASS】+ T1/T2 零面板错 + canary 4×2 新≡旧（tm_v351 = 36d43c6）跨树 RAW+savenorm EXACT【无输入结构免疫】+ mobs-on 探针实体 0；PITS 434-437 四坑）；**v3.52.0 后续批 = V3-25 4.0 预发布实机反馈（门 243，11-24/25：用户实机 6 条报障，4 代码批 + 1 文档批提交，banner 维持 3.52.0——①demo 固定第三人称 + kDemoOrbitDistance 2.5m 近轨 + 录制 C no-op【用户否决第一人称默认 + 「4.0m 太远画面空旷」；表现层证明 = canary 4 savenorm ≡ 第一人称时代存档】②主菜单 UI ×4【教学条目宽窗居中（行 rect (w−333+1)/2，锚定值恒等 + 853 宽回归钉）/ 设置页返回钮（id 33）/ 子页操作按钮字号统一 1.5（标题页 2.0 保留）/ 首页全景平移减半（171s/圈，帧锁定纯函数）】③字体 +2 停/暂【代码点序插入 + 后缀 re-cell +1/+2，atlas 2272 不扩留 2 格 headroom，FNV re-pin f5c00ef99dad4594——项目 FNV basis 17 位历史变体 PITS 439】④游戏内 ESC 暂停面板【solo 双击 ESC 形 = 开/关（首 ESC 释镜在 update，次 ESC 开面板在 loop）+ 已暂停/继续/保存退出（0.55 暗帷 demo 面板孪生）+ 暂停 = 模拟全冻结【skip update/net 钩子/m_frameCount，dt 块先行 = 恢复无跳】+ 继续点击立即重捕获【MC 回游形】+ 联机 ESC 遗留退出保留【锁步偏离】+ 死亡/面板开/捕获期三门前置不可达】；3031/3031（+3 暂停 layout/step/词表面）+ 冻结证明【暂停中 2s 墙钟两帧 RAW 恒等 + 对照运行全帧 diff 138】+ 保存退出臂 rc 0/766B + 继续臂准星实证 + net 客户端臂零暂停 + S1 ≡ base20 247963 B【re-cell 像素惰性免重锚】+ canary 4 ×2 RAW + savenorm ≡ 第三人称时代参照；PITS 438 两坑【xdotool ESC tap 伪重复 + click --window 合成事件 SDL 不收 → mousedown/mouseup XTest 形】）；**v3.52.0 demo 重拍批 = V3-24 批量⑤ guide_food 全链农耕重拍（门 244，11-25：用户实机 3 诉求 + 重拍中相机 2 报障，banner 维持 3.52.0——①种植链体现【场景手术 24 预种麦→air 空田 + 5 格凸起泥土条【齐平版挖射线被邻石顶面遮挡否决】+ h0 预置麦种×5【项目无野麦 = prepared-start 先例】：挖土 5→E 泥土变耕地×5→放耕地 5【条带留空 = 结尾「下一代耕地」面】→田北行种 5→生长→收割→面包×3→吃×2→饱了即收【用户第三轮：吃完 360° 巡视砍除】，9717f 2:37】②生长加速【新 dmo world-spec 字段 `growth_speed` 场景形 strict int 1..8 absent=1 位级 + cropGrowthSteps/saplingGrowthSteps 尾参 paceFactor【区间/pace 钳 ≥1 + roll 值不变 = 高速通过帧是基础档确定性超集】+ m_demoGrowthPace 会话态零 format + sim 不 bump【旧 dmo 无字段位级 / 新 dmo 旧二进制 strict 拒收】】③逐 beat 底部提示【新 demo 事件 kind `hint`【panel_click 16a 先例】：author 独占 + strict ≤24 码点 + 字形安全 fail-fast【缺字 init 命名拒收 U+XXXX】+ net --script 命名拒收 + 表现层不入哈希 D21 孪生 + replay 底部中线渲染【教学行同位】；replay 期教学系统休眠 m_tutorialEnabled=false D12 扩展【会话旗零 format】；10 条提示全 471 字形表内】④重拍中相机双修【用户实机第二轮：旋转卡顿 + 「视野突然从面向方块变侧边沿着方块」——sweep 50 步/600-1600f 楼梯 → sweep_gradual 默认 3 帧一拍【mining 验收口径】+ walk_leg 单帧 auto-face snap【最多 180° 一帧硬转走路方向】→ face= 参数【平滑预转 + 面朝目标走路路，w/s/a/d 相对键自动选】+ look_ground/look_point/place_at/place_ahead 单帧全量瞄准【19-58° 瞬间低头】→ 全插值 2 rad/s 档【RMB 落定 +25f】+ beat 帧计数落后 cursor 堆叠坑【渐进瞄准改放置时序，末格耕地静默没放成 h2 余 1 实证】→ place 后 g._now() 重同步】；3040/3040（+9 V325Demo 6 + Growth pace 3）+ author ×2 字节恒等 + S1 ≡ base20 247963 B ×2 + S2 ×2 RAW/savenorm EXACT + 终态钉【h0 麦×1/h2 面包×1/饥饿 17 sat 11/条带耕地×5/田北行空/实体 0 = 麦粒×10 算术 5 株全 wheat_7】+ 空闲审计 max 静帧 0f + 生长视觉臂 beat sheet 12 拍 + canary 4 ×2 RAW/savenorm EXACT【跨树 savenorm EXACT 仅 example/tutorial_fly 差 tutorial.id 一行 = 教学休眠预期偏离记档；solo 非 demo 跨树 RAW/savenorm EXACT】+ 性能 A/B 同档【OW 900f median 交错 + swap 14.9】；PITS 440 十坑【齐平条射线遮挡 / 反向走跳残速 0.45m / 同排 cross 块遮挡播种 / E 面板 out 每点击 1 份 / 磁吸 2.5m 非拾取距离 / $((n+500)) bash 陷阱 / walk_leg auto-face snap / 渐进瞄准 cursor 落后 / serialize 漏写 growth_speed / raw string 定界符撞 JSON】）；**v3.52.0 demo 重拍批 ⑥ = guide_regen 受伤与回血重拍（门 245，11-25/26：18344f 5:05 → 2548f 0:42，用户 4 轮实机反馈——①瞭望减半 ②去左右扫 + 回血前后视角静止 ③瞭望 2 倍速 + 10s 内收 ④回血完成后 23s 发呆砍到 5s；**16b 隐藏 bug**：回血门槛 = 饥饿 ≥6（config regen_hunger_threshold，非「吃饱」18）= 原版顺序血在吃面包前回满 → beat 重排「摔 → 落地即吃 → 看回血」（tick1 落进食道后 18f）+ 落地 honest re-anchor (10.5,54,-10.087)【v3.36 走位模型 vs 16b 旧 pin -10.04】+ 5 条动作面提示【站/柱/摔/饱/够 缺字措辞规避】；3040/3040 沿用零 C++ 变更 + hp 轨迹探针【f750 18/f1530 19/f1770 20】+ 终态钉 hp20/饥饿19/sat3/面包×1/实体0 + 空闲审计 0 静帧 + S2 ×2 RAW/savenorm EXACT；PITS 441 三坑【门槛探针实证 / landing pin 跨版不搬运 / 静止段 = 末事件 +5s】）；v3.52.0 demo 重拍批 ⑦ = guide_house 测量驱动建造重拍（门 246，11-28/29：V14 序【床夜窗前置 / 环带先于内部板 / 窗洞 ring 后 slab 前 / 尖顶保 / 拆净 / 收地面】+ **测量驱动建造编译首支**【编译器生成全部瞄点/站位/走位、游戏当预言机、`--probe` 状态判据 + 逐拍审计，**零手写坐标**——架构权威 `docs/V3-26-BUILD-AUTHORING-ARCHITECTURE.md` §0–§24 + phase ⑦ `docs/archive/phase-3.52.0-demos.md`】+ **v2 终数 91 拍 19459f 05:24 全状态绿**【审计 91/0 + FINAL 0/0 + sleep 三效果断言 + 终态 73 格 14/14 + 空闲 0f + ×2 RAW/savenorm EXACT + 零级联证书 25/25】+ **door 木门新块**【数据驱动零核心：wood 族 / hardness 1.5 / atlas [0,13] 空格零移位 179→180 / 既有 138 tile 字节恒等 / 测试 re-pin 5 净零】+ 场景预置 glass_pane×5 + door×2（用户定案"直接初始就给"）+ **src canary 16/16**【本批 9 个 src 诊断面零 sim】+ 走位 8 档表 + 门 R1–R7；banner 维持 3.52.0，零 format / sim 不 bump，测试 3040 不变；PITS 442-464 二十四坑）；**v3.52.0 demo 重拍批 ⑧ = guide_palace 全修重拍 + 节奏族（门 247，12-01/03：15347f → **17899f 04:58** + scene time 0.25→0.68 + dmo speed 6 默认——用户四改点全采【①塔去飞行 pass-first-place-later【角塔挡墙顶通路实证】②t2 A 外侧线连续化【v5 "内核异常带"复核 = 作者侧楔死 + dmo 自带 hunting burst，内核逐事件精确忠实 k=0.0025 算术级 + pv6≡pv8 savenorm EXACT = 内核 100% 无罪】③结尾广角 30m 半径 360° 环绕【25m 升降 + fly-out/in + 平台内降落，替 2.5m 贴墙近距航拍】④门洞 4 door】+ v6→v6f 五轮测量驱动 probe【1mm flush 楔 / hold-4 穿透 / ramp 过冲座位 / fall 朝面定 / 闭集键】+ v6f 终态 11/11 + ×2 save RAW EXACT + 空闲 0 静帧；**120fps 烘 dmo 否决**【PITS 471：dt = 移动积分时间步首分叉 f960 实证】→ **dmo world-spec speed 字段**【scene 形 {0.5,1,2,3,4,6} strict 闭集 + absent=1 位级 + 消费 = 回放初值【CLI --demo-speed 显式覆盖面保留】+ speed>1 ⇒ 演示循环 vsync-off 热循环【pacing-only sim 位级，出口 restore】+ 2× 保热循环 / 0.5× 保容量面】+ **N 捆绑 pacing**【整数 speed {3,4,6} = 每渲染帧 N sim 帧——渲染瓶颈机（本机 BDW GT2 demo 负载 11.5fps 先决实测）6× = 321 sim-fps 短窗 / 22min 持续全片【热节流双值报 PITS 473】+ **确定性门 = 6× 全片 probe save 逐字节 ≡ 1×** + 触摸板滚轮去抖【接受步 sim 帧间隔 ≥9 PITS 475，纯函数单测孪生】+ 呈现修【scene 0.68 字节级手术 + 广角结尾——黄昏开工/夜砌墙/黎明装门/白天巡视】；canary 16 矩阵全 EXACT ×2 轮 + **3043/3043**（+3 speed/N 捆绑族）；PITS 465-476 十二坑；开放项 = S1 挖净时间相关异常 PITS 476【呈现修恢复轮项】）**；**v3.52.0 demo 重拍批 ⑨ = guide_materials v2 场景参考范式重做（门 249，12-03/04：宫殿 v2 范式 = 场景完整参考 + demo 只做最后部分——场景 7 biome 床（x9..21 交替 z−15/−13）+ 标本墙 stone_bricks 21 格 + 7 槽；demo 7 循环【破 1→磁吸→上墙 列 1:1】+ 真实挖掘时长【裸手非 fast 族 + 镐 fast 族，PITS 484】+ 8 逐 beat 提示；**probe 八轮 mm2a→mm2j**：死腿定性 = 无 journal 格 worldgen 默认非 air【PITS 483 → 场景 v2.1.1 走道显式 carve 9186c948】→ wleg 诚实重同步证伪【PITS 485①】→ **用户裁 (c) 合并案**【iron_ore drops=iron_ingot 规格矛盾 PITS 486①：场景 v2.2 slot 5 预置 iron_ore 块 md5 1c0bcfe6 + L5 手持 ingot 展示拍【不放置】+ 教学点「矿石变锭」并排】+ 动态选槽【pickup 恒落首空 L1-4 '2'/L6 '3'/L7 '3' PITS 486②】+ face_to 拆分预转【转向 clamp 1.2-rad 错向腿 PITS 486③】+ via x10.0 + 挖掘 stance zb+1.4 瞄点 ON 面 t≈1 + z/x 末段 0.5-1-m 收口【PITS 486⑤】+ 开场 P0 环扫走位砍 = 静止 60-f 全貌 + aerial 砍【SURVIVAL 结构性不可达 PITS 485⑤】；**mm2o 全绿 14338f 03:58**【7/7 槽 material-exact = 6 放置 + 1 预置 + 7/7 破 + 零误破零 stray 零实体 + 0 ERROR + iron_ingot 手持 + **bookend 收尾轮（用户裁：终帧机位 = P0 原视点 ±0.05-m 断言 dpos (+0.028,+0.009) 带内 + hint 移抵达触发）**——走腿结构四轮定案：两腿路线 +0.15-m 系统过冲 vs 单腿 −0.12-m 欠冲 → 单腿 + 偏置 0.14 = PITS 486⑥】+ save 五向 RAW 字节恒等 51446 B【A/B/C 6× + D --demo-speed 1 + probe = 6×≡1× 最强形】+ 前缀逐字实证【f90 全分辨率帧 ×2 字节恒等】+ 空闲审计 477 张 0 同态 + --list-demos 交叉检 03:58 + 交图 fullres/ 7 张【终帧 7 槽单帧全可读目检 + bookend 并置】；零 C++ 内容相位 3043 不破；PITS 483-486 五坑）**；**v3.52.0 demo 重拍批 ⑩ = guide_river 引水成河 v2 场景参考范式重做（门 250，12-05：19841f 5:30 → **9635f 2:40** → **9217f 2:33**【12-11 无效时间修剪批】，用户 12-05 裁定 (b)【西半预挖 + demo 裸手挖东 7 格】+ time 0.6 黄昏→夜 + bookend【终帧 = P0 原视点 ±5cm——x1 列干路直走回，x1 未挖 = 结构性干路不经沟】；**场景 v2 = 完整参考**【gen_guide_river_v2.py → mk_scene 重建链幂等 md5 8e218390：西 8 格预挖 + 营火 LIT x10【cross 非实体 = 踏过 + 水力凹口】+ 池 4×4 十六源 1-deep 密封 + dirt 表层裸手挖掘面 + P0 (1.5,54,-4.5) yaw -π/2 pitch -0.25】+ **mobs pin = 重拍批首个带 C++ 内容相位**【rv1 门内捕获：夜窗 4 僵尸围攻杀 demo 玩家 = config 域生成 dmo 不可表达 → 新 dmo world-spec `mobs` 严格 bool【scene 形 only / absent 位级 / present = 会话覆写 m_mobs + nether/end 双子三处，仅 spawn 门零 format】+ MobsPinWorldSpec 族——3044/3044（+1）】；16 拍测量驱动【编译器生成全部瞄点/站位/走位 + 游戏当预言机 --probe 逐拍 re-pin 零手写坐标：裸手挖 x11..x17 真时长 + 磁吸 → 舀 1 (18,53,-13) → 倒水 W (2,53,-7)【营火熄灭 T0+22 律 verbatim】→ 西坡级联 8→1 → 舀 2 (18,53,-12) → 倒水 E (17,53,-7) → 东坡 8→2 V 形合拢 → 火把 (14,54,-5) 水火对比【顶面中心 aim 站位无关 PITS 487⑥】→ **17-m 1-deep 趟水横渡**【脚 y54 = 水面 = 平台齐 = 走速 0.071-m/f 非游速 PITS 487③，单段 hold 无跳无 step-out】→ 第三人称双行巡视【北 z-4.76 俯瞰全沟 / 南 z-8.52 观池，东端 21.26 缘 2.2-m margin】→ bookend 回 P0；11 提示全 471 字形表内】+ **rv1→rv15 十六轮 probe**（vd24 迭代面 PITS 487⑨）；**门 250 全 PASS**：五向 RAW 字节恒等 214302 B【A/B/C 6× + D --demo-speed 1 + probe = 6×≡1× 最强形】+ S2 双臂 vd80 默认 config【**mobs pin E2E 首考**：save RAW EXACT 1635332 B + savenorm EXACT + 实体 0 + 截图 289/321 RAW + 32 = 读回相位竞态 PITS 411⑥ 扩展【B(9630)≡A(9570) 60-f 相位实例 = 仅太阳差，世界态零 diff save 权威】】+ 空闲审计双臂 0 静帧【户外太阳恒动】+ canary 4 矩阵【新 a==b RAW ×4 + 跨树 tm_river_old 8adff8f savenorm EXACT ×4 + 跨树 RAW EXACT ×4 = mobs pin absent 位级结构免疫】+ S1 ≡ base20 247963 B ×2【banner 3.52.0 不变免重锚】+ 性能 A/B 同档【upd med 0.703/0.737/0.743 vs 0.698/0.761/0.730 交错 + swap 14.7-14.8 同档 + changesApplied 9/2/1 vs 9/3/1 real-dt 域 + 跨树终档 savenorm EXACT】+ --list-demos 交叉检 OK 02:40 + 交图 9 张【六张目检】；PITS 487 九坑【mk_scene .json.gz 漏改 / 夜窗 mobs pin / 1-deep 走速 / honest-track 轴翻转 180° / canPlaceAt 自重叠静默拒收 / 顶面中心 aim / 边缘起步 53% / chunk GAP 损失 / probe vd24 迭代面】+ **12-11 修剪批**【实机报「很多查看的时间」：观看静窗审计 62s（38%）→ ~36s——4 sweep 保留（240f 缓扫 = 镜头运动）+ 站桩 540/240f→60f/0f + 点击静窗 120→60f / 240→120f / 120→90f；PITS 488 三坑【sweep 游标消耗漏计 = 走扫 130f 重叠 yaw desync 全链脱轨 / dip 抽奖 = 1-m 沟行穿越 14f vs 下落 15f 临界态 → slow-hop 8f 最小跳 ×3 + 50f dwell 结构解 / 水池 dent 陷阱 = 池角行 level 7 痕高速入水沉底 → 路由恒走干列】+ 重验全绿【pacing 四向 RAW 恒等 + S2 save 1628657 B + 空闲 0 静帧 + 交叉检 9218f 02:33】）**；**v3.52.0 demo 重拍批 ⑪ = guide_night 黑夜历险 v2 短夜重拍（门 251，12-11：18301f 5:03 → **4800f 1:20**，死时审计 192s（63%）→ 静帧 ≤2.5-s，用户定案全预置 + 短夜 150-s；场景 v2 = v1 字节手术【预置 bow/箭×4/火把×4 + table + fires 3.0 钉幂等 + **seed 7 保留 = spawn pin 逐位**【帧绝对 roll 与场景 time/day_length 无关】——config seed 重猎否决：123456789 首批含 skeleton】；**C++ 三面 + 一修 3047/3047（+3）**【dmo world-spec `day_length` 60..86400 strict【夜 18000-f→4050-f「活到天亮」等待→结局】+ **demo scene seed 采纳**【场景文件 seed 预读 → m_config 单源覆写——修 v1 场景 seed 7 vs 用户 config 123456789 = 实机菜单打开命名拒收的用户面 bug，其余 10 config-seed 场景 = no-op 带】+ hhmob probe 面【/tmp arrow_sim/aim_from_log 重启清空 in-tree 重建，combat re-pin feed】+ **re-anchor 读序修**【先读 timeOfDay() 再改 scale = 900-f 时钟漂，用户 config day600 才触发 TDD 双 config A/B 捕获】】；8 拍测量驱动 4 轮【kite E 19-m → 4 箭 full-draw **kill f1775 = 安全窗 f1741-1859**【post-kill tick f1800 = 帧绝对 roll 预测 sheep = 实测逐字，skeleton 危险 tick 避开】→ 火把环 ×4【顶面中心 aim y54.0——y53.5 = 1-cm 格边界抽奖 4 把 z+1 行捕获】→ sweep 240-f ×1 → bookend 回 P0 + 地平线 + 日出 t0.0834】；终态 火把 4 格精确 + hp20【zombie 1.6-m 处先死近战零】+ bow dmg4 + rotten_flesh×1 磁吸 + entities 0 + time 0.0834；pacing 四向 RAW + S2 双臂用户 config【seed 采纳 123456789→7 + day_length 150 双 E2E】+ canary 4 跨树（tm_night_old 6a35889）EXACT + S1 重锚 249765 B【用户 ui 2.0 时代】+ 交叉检 4801f 01:20；PITS 489 六坑【re-anchor 读序 / 场景 seed 用户面拒收 / DSL 返回值形族 / 火把顶面中心 / kill 帧安全窗 / hhmob in-tree + sweep legacy 形】）**；**v3.52.0 demo 重拍批 ⑫①⑫② = 维度远征章：下界传送门重拍 + 下界合金（门 253/254，12-12：用户 12-12 裁维度章 4 支规划【下界传送门/下界合金/末地传送门/末影龙，④ = A 真实弓战——本批做 ①②，③④ 后续批】；**⑫① 下界传送门 10865f 3:01 → 2817f 0:46**【recon 用户 config 实证 v1 内容事故 = 无 mobs pin 时 hoglin f3300 打死 demo 玩家【70% 尾段死亡屏冻结——门跑 mobs-off config 掩盖，PITS 489② 族第三案】+ 灵魂沙坑 = 落点区 biome soul_sand_valley 0.4× 走速 → 4.3 校准 walk 模型每腿 2.5× 高估 → **v1「walk loop」实际 4×3-m 原地小圈**【走速 30-f 剖面 1.14 b/s 反解】→ scene 表层手术 y52→netherrack 266 格 + legacy 瞬时 sweep/2400-f 下界静帧全换 300-f 缓扫 + 5 hint + speed 6 + view_distance 8 + mobs false；**v3 手建门框 2817f → 6748f 1:52（门 255，12-13：用户实机报「下界传送门的搭建没体现出来」= v2 场景预置 14 格黑曜石环 demo 仅点火+传送；v3 = demo 亲手搭整框：物理根定案 = 4×5 帧封顶 y58 行无脚手架结构性不可建【顶面命中须眼高于面 + 引擎跳峰（v0 8.5/g 32，实测升 1.2m）自 1 高底行台仅 57.75-57.82 < 58 差 0.25m + 2 高泥土台峰眼 58.82 过 0.82 裕量】→ 场景 v3 = v2 −14 obsidian + h1 obsidian×14 + 4 泥土 2 高脚手架【scene 参考范式，md5 d4486e32 幂等 ×2】+ 结尾裸手挖回 0.75s/格「收回高台」教学面【终世界 = 干净 14 格帧 journal 净 +14】；17 拍测量驱动【底行 ±2 对角遮挡 = 直南站位族 / step-up 腿 hold=35 长持 = W 必按住过到墙（no-wish no-lift 族）+ 全 drop/step-up 后 probe reanchor / (4,58)(7,58) 跳放 apex f+16 钉 + 长射线跳 standing pre-look / (5,58) 右跳 3.5m 先于 (7,58) 序 / (6,58) 地面陡瞄 pitch 1.20 / 点火回 v2 出生点站位（razor 角点裁决）】+ hint 8 条核证措辞【建造传送门/先上高台/门已建成/收回高台 + v2 五条原样，搭/框/曜/脚/架/跳/拆/站 全缺字族】；门全绿 = pn1→pn6 五轮 0 拒收 + S2 save RAW A==B EXACT 4164 B + pacing 四向 RAW 恒等 + 空闲 224 张 0 静帧 + author ×2 + canary 4 跨树 EXACT + S1 双锚【title 249750 B ×2 + game f60 跨树 EXACT 零字体延续】+ 交叉检 6748f 01:52【index re-pin 单行】+ v2→v3 journal 对拍 636+70【y35 熔岩袋既有 real-dt 沉降域，袋 obsidian 6 逐字节同】= 帧 14 格手建 vs 预置逐格恒等；零 C++/零 format/sim 3/banner 3.53.0；PITS 493 七坑【底行 ±2 对角遮挡 / step-up W 释放先于慢 ramp 到墙 / 跳放 apex 时序 + pre-look / 陡瞄双平面交点成员 + no-target 先查支撑 / 建后 beat 自产结构遮挡三案【含点火 razor】/ 交付帧 hint 截图一帧滞后 / 磁吸驻留 150f】】**；**⑫② 下界合金 6358f 1:45 新支**【V3-4 netherite 链 11 支零覆盖首演示——**首个非 overworld scene**（player.dimension=nether，applySave 采纳 + ensureNether 构造 + setWorld 换绑实证）+ 场景五面手术【overworld 框点亮 6 states + 基地熔炉预点燃料 4800 子步 + nether 表层 patch 399 格【返程路 x<10 仍是灵魂沙 = 走位脱轨 nt_p10 捕获】+ 4 矿洞已挖参考 + 预置返程门 26 块 6 states】+ **设计 = 真实 MC 流**【probe 双坑倒逼：D9 容器态 overworld-only = 下界熔炉开不了面板 + bootstrap 死锁 = iron 镐 vs debris 错误工具 0.1× 37.5-s/格】→ 下界参考 → 返程 → 主世界基地 4 熔【「Furnace smelt complete: netherite_scrap」×4】→ 2×2 合成锭 → 升级胸甲 → RMB 穿上【终 armor netherite_chestplate = ④ 喂甲】；终态 overworld (7.08,54,-1.48) hp20 + inv 仅 h0 铁镐（全链消耗干净）；门全绿 = 3048/3048 沿用 + 双支 S2 双臂用户 config（①3937 B/②4467 B save RAW + 截图 92/93+211/211 + 空闲 0 静帧）+ pacing 四向 RAW 恒等 ×2 + canary 4 跨树（tm_dim_old bc60ef5）RAW/savenorm EXACT ×4 + S1【菜单 f180 ×2 RAW 249750 B = v3.53.0 锚 + 游戏 f60 跨树 RAW EXACT】+ 交叉检 2817f 00:46 / 6358f 01:45 + index dimension 章 2→3 条；零 C++/零 format/sim 3 不 bump/banner 3.53.0；PITS 491 三坑 + 492 五坑【D9 容器态 / bootstrap 死锁 / select 1-based / track-scene 一致 / probe mobs pin】）；**⑫③ 末地传送门 5733f 1:35 新支（门 256，12-13/14）**【维度章第三支 = 末地传送门「搭建」体现 + 进末地 + 返程【与 ⑫① v3 对仗：① 放块 ③ 嵌眼】：场景 = guide_dragon v1 字节手术【库存只留 h0 ender_eye×12，md5 48682fc6 幂等 ×2】+ **嵌眼段 v1 逐字复用**【12 RMB 54-f 节奏 + GOOD cell (6,4) 末位 PITS 421 + 激活 f1088「End portal activated at (6, 54, 6)」】+ 末地 38-m 步行 tour【走速 4.3 b/s 实证无灵魂沙坑 + 4 缓扫：台地全貌/出口远观/近观水晶同框——雾 48-m 结构藏台地缘与塔晶 = 全貌 = 雾地平线 + 无天天穹】+ **出口传送门返程**【踩 (2,53,1) 无火行跨框 PITS 494① + from (0,53,1) v1 同形 + 落 spawnPoint 无床回落】+ mobs false【纯净末地，末影人/龙 = ④ 主题】；终态 = 出生点正对点亮门【eyed 12 + portal 9 精确集 + 库存全空 + hp20】；门全绿 = ve_p1→p5 五轮【首跑晶火头伤死亡 bis×14 定案】+ S2 双臂 save RAW A==B EXACT 3138 B + 截图 191/191 + pacing 四向 RAW 恒等 + 空闲 191×2 零同态 + canary 4 跨树 EXACT + S1 双锚【title 249750 B ×2 + game f60 跨树 EXACT】+ 交叉检 5733f 01:35 + index 章 3→4 条【guide_dragon seq 3→4】；零 C++/零 format/sim 3/banner 3.53.0；PITS 494 三坑【D9 晶火头伤跨维烧死 = 走线禁区 / step-over 腿悬停卡框缘 / 未 pin rest 级联脱轨出平台坠沟 2700-f 静默 = 终态 y 断言唯一哨兵】】；**末地天空紫色黎明（12-14 用户实机诉求，⑫④ 前置）**【①「末地天空太暗看不清龙，不能太亮，早上的天空可以是紫色」→ kEndSkyColor 0.05/0.03/0.06→0.30/0.22/0.45 + kAmbientEnd 0.25→0.45【End-scoped 双常量，雾色同源自动跟】；门臂 = 3048 沿用 + guide_end 存档跨二进制 RAW EXACT【sim 位级】+ 末地段 98.5% 像素紫色黎明生效 ×3 跑帧锁定稳定 + overworld 61/62 帧字节恒等【f1800 单帧截图竞态 = 既有 Mesa 无头读回族——旧二进制 f60/f4770 同款实证 PITS 411⑥ 扩展，位级权威 = save】+ guide_nether 跨二进制 EXACT + canary 4 跨树 EXACT ×4 + S1 双锚【title 249750 B == 门 256 锚 / game f60 跨树 EXACT】；②「龙太小很简陋」= MC 式模型重做下提交【1.8.9 ModelDragon 源码核证规格：翼展 15.5 块 = MC hitbox 16 / 身 1.5×1.5×4 / 颈 5 + 头 1³ + 颚 / 尾 12 渐细 / 4 腿 / 双段翼扇动】】**；**⑫④ guide_dragon v2 末影龙真弓战（门 257，12-14：15214f 04:13 --dragon-damage 200 仪式 → **40755f 11:19 真弓战** = 用户 12-12 裁 A 真实弓战定案实现——**41 箭 4-perch 11+11+11+8**【200HP÷4.948 箭伤，perchDamage>50 起飞门】+ **6 晶前置**【出口 2 LMB 裸手 f1839/f2036 r3 爆 25 y52 坑 fill 29 / 塔 4 箭仰射 f3913–9148 高弧窗 3-4.7°】+ kill f39549 + 仪式 23 orb = **xp 200 全收**【单 dip 入口 + 2.8-m sweep 60-f 倒计时融合 travel (0,53,−1)】；**44 盒 MC 龙模型**【1.8.9 ModelDragon 源码核证 16×8 hitbox 翻倍/翼展 15.5/身 4+颈 5+尾 12 渐细+头 6+颚+翼 4+腿 12 三段式/扇动主翼 0.2 同相+翼尖 0.75 半周折叠+颚 0.2/3 tile 复用+1 新 atlas 180 零移位/A-B 面积 2-8× 解决「太小很简陋」/DataPinned re-pin 净零】；场景 v2 md5 29c40e36【点亮门 12+9 零 states rescan 环完整必须 / 甲 pre-worn 终 damage 0 / bow+箭 60+面包 3【防 24 点饥饿消耗】/ **glowstone 543 光带 lattice** = 末影人 0 结构性压制】+ mobs TRUE 显式 pin + **hhdragon probe 面**【perch 帧位+hp 阶梯+光带只读，probe 门内零 sim】；RET 站位 distH 16.6 > detect 16 = **0 growl/0 cloud 结构性**【战斗位龙感知外】+ perch 盒底 y56.5 > 玩家头 54.82 = 无接触约束 + 箭道盒底进入不变量 = 新盒逐位继承旧 pin；门全绿 = 3048（re-pin 净零）+ S2 save RAW A==B EXACT 5135 B + pacing 四向 RAW 恒等【D = 1× 全片 11.3-min 墙钟】+ canary 4 ×2 RAW+savenorm EXACT【三面零 sim】+ 空闲 1358 张零同态 + 模型 scan 48 ×2 + 交图 10 帧；**40755-f 超 3-10-min 档 = RNG 定案不可裁剪记偏离**【41 箭整除+4-perch+480-f/箭契约+间隙 497/1662/6627-f 流下界】；PITS 495 三十四坑【弓 LMB 近战面 / 落伤激怒+光带 lattice / opaque 不存光 spawn 穴 / blast relight stale / 高弧窗 / 全程 measured pin / look 返回值 / 轴对齐分块 / cell 双符号 / spin 收口 / 锚终版前缀 / 饥饿面包 3 / 框顶无重叠 / magnet 域 / cursor≠rest / end 三键 / 环 rescan 孤儿 / orb 地面函数 / 部分切片 step-up / yaw 非包裹 / 穿越 60-f / 凝视 hold 重叠 / from-rest 欠交 / LMB destroyable 门 / 盒扩容箭道不变 / 全黑读回竞态 / swing X 轴唯一 …】】**；**--panorama 生成器堆越界修复 + 全景再生（门 257 门内捕获，12-14：ASan 双定案——① netAddPlayer 的 m_remoteFrameMax off-by-one【solo size 0 vs 其余向量 size 1，while 按 m_players 终止只长 1 格，slot 1 写越界；v3.47 staged Steve 起潜伏，堆 padding 吸收至 v3.52/53 布局漂移引爆 double free】② WM 平铺漂移打穿 stitch【全景窗可缩放 = 暖机 2-min 被平铺 640×360→1440×1200，tile.width 破 640 假设 memcpy OOB——PITS 424④ 族全景面】→ 修 = fill 循环 + resizable false + stitch 前形状断言 loudly-fail；全景 ×2 字节恒等 2677703 B + tile 6 龙暗簇 126→406 px 44 盒入镜 + 散差 = v3.53.0 worldgen 后资产过期面一箭双雕 + S1 title 重锚 249750 B【16 px 亚阈值边缘带有界】+ ASan 0 报 + 3048 净零；PITS 496 两坑）**；**guide_fire 火与熔岩中的护甲（门 261，12-15：生存章 seq 3 = 13380f 03:43，V3-15 netherite 三抑制首演示——campfire 点燃 5HP/s 燃烧阶梯 20→17 实测【inLava 点火门内 = 熔岩实际 9HP/s 1-s 即 -9，裸装教学不可行 = 主会话裁接受偏离不演示】→ 4 件 RMB held-piece 穿甲 → **穿甲踩火 254f 零伤**【isInFire 视觉保留 ∧ hp 恒 ∧ accumulator 重置】→ **穿甲趟熔岩沟双程 inLava 76-f/程 hp 恒 20**【1-deep 动量横渡 = 沉底 swim-pace 1.67 b/s 非水面 walk-pace = 水/熔岩物理差 probe 实证记偏离】→ 东侧铁×4 磁吸【98-s 捡取 = 120-s despawn 红线内，B6 展示 900→300f 前移】→ 进食 1 面包【满腹 hunger<20 拒收真前置】→ 火把 (14,54,7) → 返程趟沟 → E 面板 → bookend；终态 hp 20 MIN 17 / 甲 4 件 0 损 / iron×4+torch×2+bread×1 / campfire 终态 extinguished【裸装踩火踏灭机制 = tag douse 设计内】/ entities 0 / fires [] / 熔岩 48 格稳定；**face_exact 新走位 helper**【face_to 1.1-rad 容差最坏 63° 提前转正 = 趟沟 27.8° 漂移冲出平台根】+ mk_scene fires 面 + hhfire 探针面（+59 行 probe 门内零 sim，+held/hunger/sat 字段——「select 不可靠」误诊澄清 = 数字键 1-6 全可靠，wheel = 速度梯设计形）；主会话裁决 = 4 偏离【①接受 + ②③④返工：趟沟/铁/进食/火把全落】；3048 + S2 双臂 RAW eca12120 + pacing 四向 RAW ×4 + canary 4 跨树 EXACT ×4 + S1 双锚 + 空闲 466 零静帧 + author ×2 + --list-demos 交叉检；零新玩法/零 format/sim 3/banner 3.53.0；PITS 500 七坑）**；
**guide_enchant 打怪附魔（门 262，12-15：生存章 seq 4 = 12501f 03:28，XP + 附魔双系统首演示——夜窗骨架 guide_night v2 同款【40×26 + time 0.55 + day_length 150 pin + seedhunt seed 260 首批 2 僵尸 + 2 被动】；**剑 vs 弓裁决：项目无 iron_sword 物品**【近战 = 手持 attack_damage：空手 1/弓 1/镐 3，zombie 20hp——数据面 fact】镐近战 18+ 击 hp 20→9.2 + 耐久 −24 vs 弓 8 箭双杀 7 击 4.2 伤甲内 = **定弓记偏离**；beat = kite 11-m【f250 起步 = z1 接触 f322 前零开场伤】→ 弓 4 箭 ×2 kill f1211/f2095 → **orb 双磁吸 45→50→55 = f2163 升级帧 lvl 4→5** → 挖 lapis_ore ×2 真时长 → **补第 8 书架**【B 7→8 = offer 三行全差 x3/5/14→x4/7/18 poolLevel 实证】→ RMB 台 + 物槽镐 + lapis 槽 → **LMB 第一行 f5798：xp 55→7 扣整级保余数 + lapis 7→5 + 词条 {efficiency:1,unbreaking:1} + xpSeed 推进** → 关面板返还 + E 面板词条 → 二开 re-roll 行差 + LMB no-op【已附魔排除面】→ 巡视 + bookend ±0.02-m；终态 hp 20【谷底 15.8 f2066 → 面包 → 回血满】/ xp 7 / 镐 dmg2+词条【入档强形】/ 弓 dmg8 / 肉×2 / lapis×5 / 甲 4 件 dmg7 / 书架 8 / 矿余 2 / entities 0；**首 offer roll 种子无关**【worldSeed^xpSeed xor 抵消 = 常数】→ **tablePos 才是杠杆**【扫 168 格定点 (5,54,-11) 双词条行 PITS 501②】；工具链 **enchant_offers.py**【offer roll + EnchantLayout 纯函数 Python 镜像逐位验证】+ arrow_aim.py 弹道求解器 + vw3_seedhunt 编排器 + mk_scene +player.xp/armor 两 strict 面 + hhxp 探针面（+63 probe 门内零 sim）；**偏离 6 项全接受**【无剑→弓 / xp 45 预置【首行 xpCost 4 需 lvl≥4 纯击杀 11 只不可行】/ 甲预穿 / 标题「打怪附魔」【升/经 缺字】/ 面包终态 0【实测 7 击】/ 弓距 2-6-m 短程弧【双僵尸贴身】】；3048 + S2 双臂 RAW c977b660 + pacing 四向 RAW ×4 + canary 4 跨树 EXACT ×4 + S1 双锚 + 空闲 416 零静帧 + author ×2 + --list-demos 交叉检；零新玩法/零 format/sim 3/banner 3.53.0；PITS 501 十四坑【附魔台无 panel_click 词表 = mouse_move 绝对位 / 首 roll 种子无关 / 双僵尸间距收敛 = 甲预穿结构必需 / walk_to 分块 per-leg 开销 / 微调腿惯性破轴对齐 / 三轮零箭 = 漏 select 弓 / 矿层级 aim / 掉落首空槽动态 / xpCost 0 日志 quirk / 镜像 65-bit 掩码 / levelForCost 降序 / 轴 ramp 超调 bookend re-pin / 开场零伤硬时限 / zsh 分词】）**；
**guide_drown 水下闭气与逃生（门 260，12-15：生存章 seq 2 = 14514f 04:01，SURV-2 氧气首演示——150 氧 = 15s 帧锁定 + 氧尽 2HP/s 溺伤穿甲无效 + 眼出水瞬充【回充早于浮面 26f = 2-deep 池几何红利】+ 磁吸水下拾取 + 2-deep 主池 32/隧道 24/第二池 18 双源水 + 单格挖除 (17,53,5) 双 step-up 链上岸【stepUp 中心列规则 7-mm 短差 PITS 499③】；氧曲线逐帧钉 E0+894 零氧 / +1044 首伤 / +1194 次伤 / 回充；beat = 入水下潜→池底磁吸铁×2→上浮回充→逃生链【jump-fall 入水→隧道 9.3-m 游→diamond 85-s 捡取 = 120-s despawn 红线内 beat 重排根 PITS 499②】→双 step 上岸】→走回→**教学性憋过头**【2HP/s ×2 实测】→浮面游出→巡视→E 面板→bookend dpos +0.031/+0.038；终态 hp 20【溺 16 + 自然回血 4】/ oxygen 150 / hunger 10 / 铁×2+钻×1 / entities 0 / time 0.653167；**mk_scene 两新 strict 面**【entities 3 键封闭 + save item-kind 全形展开 / strip_fires = worldgen 火 y<50 翻 air + fires[]，y≥50 点名拒收——PITS 385 族第四案：4 团 y35 地下火 remaining 墙钟漂 gzip 1 B】+ **hhair 探针面**【game_init.cpp +29 probe 门内每帧 o2/dt/eye/hp 非 probe 零面】+ 16×16 平台装不下 4+6+3 内容列 → 20×16 偏离记档；3048 + S2 双臂 RAW A==B eeb43193 + pacing 四向 RAW ×4【全 --frames>total】+ 空闲 483 零静帧 + canary 4 跨树 EXACT ×4 + S1 双锚 + author ×2 + --list-demos 交叉检；零新玩法/零 format/sim 3/banner 3.53.0；PITS 499 十一坑【swim face_to 残差跳块 / 120-s despawn 红线 / 台阶 7-mm / W-hold 过冲 / worldgen 火 real-dt / journal 重复 / longhold 标定短腿 / chunk 漂 / 面板位洞 / 回充帧语义 / crouch 键词表缺席】）**；
**guide_dragon v4 时长减半（门 259，12-14：用户「11:37 龙战节奏确实挺长的，可减半」；41860f → **21303f 05:55 −49.1%** 命中 ≤21500f 帧目标）：三杠杆全作者/场景数据面【src 零触碰，sim 3/format 33/banner 3.53.0】——①箭周期 480→200f【满拉机制下限 + 41 箭 probe 全中；STANCE' 往返全裁；RET' 16.61 > detect 16 全程 0 growl/0 cloud 加强；弹道 65°→52°【16.6-m RET'，近缘 8.61-m 窗 [42°,59°]，38° 打地 PITS 498③】】②s4c/s4d/s4a/s6 冲刺化【walk 4.3→5.6 b/s + look-tier 2.0：s4c 7019→5647f / s4d 1364→1133f】③**场景 seedhunt**【龙 RNG = currentSeed()^kSaltDragon → 间隙 seed 函数；16 候选取 seed **123456796**（唯一 ≤21500f 完整解）；gap 9675→**3316f** = 3270/31/15；scene v2.2 = v2.1 + 仅 seed 字段 journal 逐格不动 md5 f763027c→13fbf33d】；4 perch P1 5895/P2 14145/P3 16396/P4 18631 / **kill f20250** / 返程落 (0.5,54,0.5) 精确 / 0 伤害（6 火球 0 命中）/ End 零非龙实体 / 6 晶破碎点名 / 终态钉全中【hunger 18 sat 1/time 0.84175/bow45/箭15/面包2/end 714 格逐格 0 diff {air62,gs597,obs54,egg1}】；门臂 3048 + S2 双臂 RAW A==B + pacing 四向 RAW 1790f793 5903 B【6××2+1×+probe 全 --frames>total】+ 空闲 710 零静帧 + canary 4 跨树 EXACT ×4 + S1 双锚 + author ×2 + 交图 9 帧 + --list-demos 05:55；**记偏离（主会话接受）** 收尾平台南缘外新 spawn 猪×2 羊×2【距玩家 3.5-7-m 低 1-2-m 零干涉，796 = 唯一解，批 2 未跑】；PITS 498 十坑【sprint 量化容差 / coast 尾漂角点 / 弹道近缘解析 / 隐形即时重驻 3f blip / 场景互踩 / pkill -f 自杀 / dmo 长度公式 / hint 闪帧 / finished dwell fires real-dt / bbox 偏离】）**；
**影子地面投影 + guide_dragon v3 重拍（门 258，12-14：用户实机 2 报障——①「满弓射龙的时候龙屁股对着我」②「龙影子没在地上——现在所有人、动物影子都紧贴着脚，而不是紧贴地面」：
**影子地面投影修**【blobShadowCenter floor(feet)+lift = 离地实体影子贴脚【龙 y56.5 悬 56.01 = 台地顶 y53 上空 3 格 + 跳/坠/飞全空中画 quad；旧注释假称 MC 形——MC 实为向下射线打地面】→ supportTopFor 同列扫描 ≤kShadowProjectDepth 16 首个 solid∨fluid 顶面，void/深井 = 不画 quad【MC 淡出读具名边界】+ 嵌入 solid 格先跳 + **站地 = 旧值位级恒等**【仅离地影子动】+ 双消费点 + test re-pin 2 面 + 常量 16；扫描列 = 实体自身列 = 未载读险结构性出；游泳 = 水面【旧 = 水底】/strider 熔岩面 = 位级】+ **guide_dragon v3 41860f 11:37 重拍**【射手位东 (17.5,0.5) → 西 RET' (-15.74,53,0.5) 镜像 distH 16.6 > detect 16 = 0 growl/0 cloud 结构性保 + 正脸 179→~0° 满弓特写 ×3【4 perch 龙头全朝 -X = probe yaw 1.58-1.75 几何定案】；**场景 v2.1 = v2 + x-16 光列 54 格**【md5 29c40e36→f763027c 主会话裁决：v2 光带 = 东线 route trail，西侧 4-6-m 生成环 light 0 = 末影人必生根【probe f9780 首生→推龙毁流→f12010 杀玩家】，列光源 56 = x17 列镜像 + 15/15 环复算 + End 段零非龙实体实证】+ 41 箭 4-perch / kill f40530-40545 / xp 200 全保 + A 钉重测【strafe 瞄玩家 = perch1 后 RNG 重决不可跨版搬运】+ H131 沿用【重标定 = 流相位漂 A 钉全废】+ 框柱 60-f travel 预算 + L 形 pass 吸西侧 orb；终态钉全中【hunger 17/time 0.4127777777772681/end 714 {air 62, gs 597, obs 54, egg 1}】+ **hhdragon probe +yaw 面** + **g139 插桩器第四形态锚**【v3.53.0 PRE-travel 注释断 OLD3 锚 = PITS 387 族续篇随版修】；**全景再生** 2677639 B ×2 恒等【delta 428 px = 恰 tile 6 龙悬空影 quad 移除】；3048 re-pin 净零 + S2 双臂 save RAW A==B EXACT 5319 B + pacing 六向 RAW 恒等 ef06b977 + canary 4 跨树 save RAW EXACT ×4【零 sim 结构免疫】+ S1 双锚 EXACT【f60 跨树 = 结构冷 / title 249750 = 龙影出窗】+ **影子视觉臂 f645 新≠旧 2759 px = U 形带**【新地面影 2637 + 旧脚位影缘 122，身体世界零差 = 仅影子动】+ 空闲 1395 零静帧 + perf A/B 同档【双轮反序漂移带交错 + changesApplied 逐位 + savenorm EXACT ×2，mobs-off config = 扫描结构性缺席】；零 format/sim 3/banner 3.53.0；PITS 497 九坑）**；**v3.53.0 = 12-11 demo 变卡修复批（门 252，12-11/12：用户实机报障「demo 运行一段时间帧率变慢；宫殿升空查看可见范围变大帧率一下掉很多；其他 demo 也会」——**四层根因全修**【①流送全盘填（用户 config vd80 cap 64 = 12853 列）→ **dmo world-spec `view_distance` pin**（scene 形第 6 可选键 strict 4..64，absent 位级，buildScene 前 m_config 单源覆写 = 「demo 确定性永不骑用户 config」，六支钉 8）②传送帧 stale-ctx 幻影盘（源维度拿目标维度坐标流送）→ 流送族四调用改传送后重解析 streamCtx ③**世界生成海下雕洞**（caveCarvesCell 不辨干湿列 → 海水灌洞网 → 密封洞柱 w6 管线每 tick 循环，TEMP-BAKE 原烘焙 + TEMP-TRACE 逐拍定案，稳态 257 格/tick / 1159 列 = 爬行真根 + 活玩海岸同款）→ **水下列不雕洞**（height < seaLevel → false，churn 257→31 = 海岸薄膜接受类）④薄膜相邻列光作业串行链 + re-mesh 积压（顶部 flush 等 50–64 ms/update = 99.11「有界成本」实证推翻）→ **churn-steady 记忆门**（World 上一 tick 改格集：period-1 自颤格光入队 + setFluid 标脏双跳 = ≤1 tick 相位滞后有界偏离，首触/收敛末格/游戏代码照常，零 sim）；四方案否决史全门内实证（整列抽干/通风口塞/口部墙/流体 L<B 规则修）；**sim bump 2→3**（worldgen = sim 面）：14 dmo 重盖 sim=3 + banner 3.53.0 + 测试重钉 8 面（矿脉计数 / cave probe 钉族【smallCells 方向钉 per-seed→聚合 7<101】/ 身份测试 {4,0,0}→{4,0,5} 全干区 + 专用 guard 节 / P90 熔岩溢出 total 553 late 222 churn 2 终局普查 18/260/72 全不变）；**3048/3048**（-Werror 0）+ 宫殿全片 **19.4 s（397 sim-fps，修复前 107–150 s 永久 9–10 帧）** + 六支 pin demo pace 全名义（materials 40.5 s/river 26.2 s/night 18.7 s/nether 184.5 s/dragon 254.9 s）+ 14 支 ×2 RAW+savenorm EXACT + S1 双锚（游戏 f60 跨树 RAW/savenorm EXACT 免重锚 / 菜单 f180 重锚 249750 B 版本行有界 15 B）+ sim-2 拒收点名 + OW 900f A/B 同档（15.7≡15.6 s）+ --list-demos 交叉检；PITS 490 四层 + 判决链 + 5 否决；详见 `docs/archive/phase-3.53.0.md`）**

  ——**3.x 矩阵
21 项 = 原 11 项全 ✅（v3.1.0–v3.11.0 门 191–201）+ 矩阵后 v3.12.0
（门 202）/ v3.13.0（门 203）/ v3.14.0（门 204）/ v3.15.0（门 205）
/ v3.16.0（门 206）/ v3.17.0（门 207）/ v3.18.0（门 208）/ v3.19.0
（门 209）/ v3.20.0（门 210）/ v3.21.0（门 211）/ v3.22.0（门 212）
/ v3.23.0（门 213）/ v3.24.0（门 214）/ v3.25.0（门 215）
+ 11-06 扩容 7 项（V3-8b ✅ v3.14.0 + V3-13 ✅ v3.15.0 + V3-15 ✅
v3.16.0 + V3-11 ✅ v3.17.0/v3.18.0 + V3-14a ✅ v3.19.0 + V3-14b ✅
v3.20.0 + V3-14c ✅ v3.21.0 + V3-14d ✅ v3.22.0【V3-14 全 4 相位完成】+
V3-10a ✅ v3.23.0 + V3-10b ✅ v3.24.0 + V3-10c ✅ v3.25.0 + V3-10d1 ✅ v3.26.0 + V3-10d2 ✅ v3.27.0【V3-10 全 4 相位完成】+ V3-12a ✅ v3.28.0 + V3-12b ✅ v3.29.0【2 人 PoC 完成】+ V3-12c1 ✅ v3.30.0【大厅/聊天/N/心跳】+ V3-12c2 ✅ v3.31.0【断线恢复
REJOIN + format 33 players[] = 矩阵收官项·V3-12 全 4 相位完成】+
**11-07 用户实机诉求 2 项全 ✅【V3-16 扩展指导 demo 族
【10 主题 3-10 分钟级：下界门/末影龙/房子+床/挖矿工具/体力/回血/皇
宫/材料/河流/完整黑夜历险——**16a ✅ v3.32.0 = 内核 + 工具链 +
pilot ④（门 222）+ 16b ✅ v3.33.0 = ⑤体力⑥回血（门 223）+
16c ✅ v3.34.0 = ③房子+床（门 224，day1 全 4 支完成）
+ 16d ✅ v3.35.0 = ⑦皇宫（门 225，build 章首支，100 块）
+ 16e ✅ v3.36.0 = ⑧材料（门 226，build 章第二支，7 biome 床
33 标本）+ 16f ✅ v3.37.0 = ⑨河流（门 227，build 章第三支，19841f）
+ 16g ✅ v3.38.0 = ⑩黑夜历险（门 228，survival 章首支，18301f，弓箭
 combat + 火把环 + 活到天亮，PITS 419 八坑）+ 16h① ✅ v3.39.0 = ①下界门（门 229，dimension 章首支，10865f，obsidian 帧预置 + flint_and_steel 点火 + 站入传送 8:1 落生成帧 + 下 frame 观下界，返程不做，PITS 420 四坑）+ 16h② ✅ v3.40.0 = ②末影龙（门 230，15214f，嵌 12 眼【GOOD cell 末位】+ --dragon-damage 200 仪式 + 珍珠 28° 40-m 一掷 + 破 2 出口水晶 + netherite 甲 enderman 对策，PITS 422 八坑）** = V3-16 10 主题全完成】+ V3-19 死亡屏计时 ✅ v3.41.0（门 231，存活行快照 3 点修，两帧臂 AE 0 vs 旧树 43px 复现）+ V3-18 存档扩展名 ✅ v3.42.0（门 232，.json.gz 新写 + 两级探测零迁移 + scene 资产随改，PITS 424 四坑）+ V3-20 菜单体验小批 ✅ v3.47.0（门 237，demo 中文标题 + 全景背景 + 字体 +12 戏 + 主机无限等待，PITS 429 五坑）+ V3-21 菜单全景接缝 + demo 返回 ✅ v3.48.0（门 238，45° tile 精确拼接 + 进程 re-exec 返回教学菜单 + --menu-open 深链，PITS 430 三坑）+ V3-21 续 全景读回修复 ✅ v3.49.0（门 239，render→read→swap + 角度覆盖门臂，PITS 431 两坑）+ V3-22 全景定格布景 + 菜单键盘 ✅ v3.50.0（门 240，45° 水平 FOV tile 精确 + scene ring 宽地平线 + 帧 0 布景 Steve/动物/龙 + 统一 m_menuSel 键盘导航，PITS 432 五坑）+ V3-23 全景混合带 + 选中高亮 ✅ v3.51.0（门 241，overlap 捕获 4800×360 + 24 列边界混合带 + spine belt 断言 + 白条 0.30/橙竖条，PITS 433 两坑）+ V3-17 主菜单系统【17a ✅ v3.43.0 标题页 + 教学入口 + 字体 +21
（门 233，S1 重锚 base20，PITS 425）+ 17b ✅ v3.44.0 设置页（门 234，8 行
表单 + Config::save 写回 + 字体 +3 不增 atlas，PITS 426）+ 17c ✅ v3.45.0
登陆 + 教学两级（门 235，文本输入生命周期 + 菜单 ≡ CLI demo 位级孪生，
PITS 427）+ 17d ✅ v3.46.0 多人页 + MOTD（门 236，WELCOME +hostName/
+ motd + 网络臂 A/B/D + R7 菜单面守卫，PITS 428）** = V3-17 全 4 相位
完成；标题/设置/登陆/教学/多人五页 + MOTD 并入】】**【大项已相位拆分 V3-10a~d /
V3-11a~b / V3-12a~c / V3-14a~d / V3-16a~h，BACKLOG 待执行项明细】**）

- **v2.0.0 = 1.x 收官里程碑**（无新玩法）：1.x 任务表 40/40 + UX-8g/UX-9
  实机报障 4 项全完成（v1.50.0 = 最后 v1.x 版本）+ 2.0.0 扫尾三件事——
  ① 1.x 阶段文档归档 `docs/archive/v1x/`（181 份 phase + `HISTORY.md`
  全史）② **第三人称准星不压头**（MC 同款：轨道点沿相机 up 抬高 0.4 块，
  头降到屏幕中心下 29-96px；瞄准射线仍自眼位 = UX-8g 不变，TP 固定视差
  = MC 同款记偏离）③ 活文档刷新到 2.0 状态。门 171 全 PASS。
- **任务只从 `docs/BACKLOG.md` 的 v2.x 节取**（11-03 三期分工定案：2.x
  「上手与体验补全」V2-3~V2-10 八项**全部完成（11-03 收官，
  tag v2.10.0）**；**11-03 收官日用户定案：原 3.x 八项并入 2.x
  = 第二批 V2-11~V2-18（XP/附魔/床/蝙蝠/染色羊/雪原 biome/顶部
  slab/AO，`docs/BACKLOG.md` 执行权威）**；**用户实机诉求提前项
  V2-19 视角/移动/时钟批已完成 = v2.11.0 门 182**（滚轮缩放 +
  双击 Space 飞行 + 24h HUD 时钟，全会话态零 format，base18 第
  3 次重锚）+ **V2-11 XP 系统已完成 = v2.12.0 门 183**（stash
  半成品恢复 + 全整数 MC 曲线 + 经验球 + 三发放源 + format 26 +
  XP 条 HUD，base18 第 4 次重锚 179027 B）+ **V2-12 附魔已完成 =
  v2.13.0 门 184**（7 附魔数据驱动 + 附魔台/书架 + 确定性 offer
  全整式 + format 27 + 面板，结构免疫第 65 次免重锚）+ **V2-13 床
  已完成 = v2.14.0 门 185**（15 色染色族 Slab 床 + 睡眠三门即时跳
  夜 + format 28 respawn + 验床重生，结构免疫第 66 次免重锚）+
  **V2-14 蝙蝠已完成 = v2.15.0 门 186**（项目首只飞行 mob：悬停
  巡航 AI + 洞穴 in-air 生成 + 0.9×0.5 展翼扇翅 + squeak 氛围音，
  零 format savenorm EXACT，结构免疫第 67 次，详见
  `docs/archive/v2x/phase-2.15.0.md`）+ **V2-15 染色羊已完成 = v2.16.0
  门 187**（shears 238 耐久 + 剪毛 1-3 彩毛 + 出生毛色流首抽 + 染色
  bare 拒染 + 死亡彩毛钩子 + per-entity 变体网格，零 format savenorm
  EXACT，结构免疫第 68 次，详见 `docs/archive/v2x/phase-2.16.0.md`）+
  **V2-16 雪原已完成 = v2.17.0 门 188**（snowy_taiga 数据驱动 +
  exclude_spawn_area 演示区结构保护 + snow 满块 + planTree 针叶 +
  音效缺陷族 13 件修复，零 format 世界演进，结构免疫第 69 次，详见
  `docs/archive/v2x/phase-2.17.0.md`）+ **V2-17 顶部 slab/双 slab 已完
  成 = v2.18.0 门 189**（stone_slab state_count 3 + drops_count_by_
  state 破掉 2 + 放置瞄准规则 + 同格合并 + partial-aware slab 射线，
  零 format bump，结构免疫第 70 次，详见
  `docs/archive/v2x/phase-2.18.0.md`）+ **V2-18 AO 环境光遮蔽已完成
  = v2.19.0 门 190（二批收官：第二批 8/8 全完成）**（经典 MC 顶点 AO
  4 档 1.0/0.75/0.5/0.3 双邻特例 + opaque ∧ 高度带闭区间 + bake 入
  既有光 attribute = 零 shader/零顶点格式，greedy MaskCell+ao[4] 合并
  键，fluid/cross/wall/fence/pane 免 AO，render.ao 严格 bool 默认
  true，**off = pre-V2-19 位级恒等**【门内 off ≡ 旧锚实证】，零
  format，**门 190 重锚 base18 ← 224468 B**【单调变暗审计 + 1 px
  z-fight 白名单】，4 偏离记档，PITS 384，详见
  `docs/archive/v2x/phase-2.19.0.md`）；**2.x 全史
  （v2.0.0→v2.19.0，两批 20 版）11-04 收官** /
  3.x「世界扩展」= **新执行权威** `docs/BACKLOG.md`（11-04 晋升 +
  逐项定案 + **同日用户重编号定案：原 4.x 命名改 3.x**【2.x 已吸收
  原 3.x 八项，回归自然序号】）：6 项全保留 + 用户实机诉求 **V3-7
  存档 gzip 压缩（默认开 = format 29，旧明文档魔数探测零迁移）已完成
  = v3.1.0（门 191 全 PASS，11-04，实测门档 6.3×/大档 5.4×）**，其
  后 V3-1 下界维度锚【超大】拆分立项【门框→下界世界→内容三段；立项
  调研已交付 `/tmp/opencode/v31_recon.md`】；**v3.0.0 = 3.x 开启版已
  发布**（11-04：重编号 + README 里程碑精简，纯文档 + banner，零玩
  法变更，tag + release）；2.x 总量 24 < pre-v2.0 的 78-84 = 用户
  采纳判据 ✓）；2.x 全史 =
  `docs/archive/v2x/HISTORY.md`（+ 同目录 BACKLOG/CHANGELOG/phase
  存档 20 份，全两批）；1.x 历史全在 `docs/archive/v1x/HISTORY.md`
  （只读，别把历史细节当现状）。
- 测试 **3048/3048**（2777 基线 + V3-8a 手柄 open 修复 1【用户 11-06 并行提交 d5a5ea6】+ v3.13.0 demo sim 族 6 + v3.14.0 V3-8b 手柄映射族 3 + v3.15.0 死亡统计屏族 5 + v3.16.0 V3-15 小批族 3 + v3.17.0 V3-11a 创造基础族 6 + v3.18.0 V3-11b 创造物品栏族 10 + v3.19.0 V3-14a 爆炸机制族 10 + v3.20.0 V3-14b ghast 族 12 + v3.21.0 V3-14c piglin 交易族 14 + v3.22.0 V3-14d strider 骑乘族 9 + v3.23.0 V3-10a 末地族 29 + v3.24.0 V3-10b 末地内容族 14 + v3.25.0 V3-10c 末影人族 31 + v3.26.0 V3-10d1 末影龙族 29 + v3.27.0 V3-10d2 召唤复杀族 5 + v3.28.0 banner re-pin 0 + v3.29.0 V3-12b 多人 net 族 10 + v3.30.0 V3-12c1 大厅聊天 re-pin 0【F3 22 行既有面】+ v3.31.0 V3-12c2 REJOIN/format 33 族 13【SaveFormat33 9 + NetSnapshot 4】+ v3.32.0 V3-16a 指导 demo 族 11【词表/展开/编解码/script 拒收/scene/索引拒收/交叉检查】+ banner re-pin 1 + v3.34.0 banner re-pin 1【V3-16c 内容相位零新增】+ v3.35.0 banner re-pin 1【V3-16d 内容相位零新增】+ v3.36.0 banner re-pin 1【V3-16e 内容相位零新增】+ v3.37.0 banner re-pin 1【V3-16f 内容相位零新增】+ v3.38.0 banner re-pin 1【V3-16g 内容相位零新增】+ v3.39.0 banner re-pin 1【V3-16h① 内容相位零新增】+ v3.40.0 banner re-pin 1【V3-16h② 内容相位零新增】+ v3.41.0 V3-19 死亡屏计时族 1【survivalStatsLine 纯函数】+ v3.42.0 V3-18 存档扩展名族 6【slot 路径族/双形枚举去重/复制重命名迁移/删除全槽/scene 两级探测】+ v3.43.0 V3-17a 主菜单族 5【布局门几何/状态机 11+4 面/词表章表 +
banner re-pin 1】+ v3.44.0 V3-17b 设置页族 2【布局门几何 8 面 hit/
状态机 11 面 + banner re-pin 1】+ v3.45.0 V3-17c 登陆/教学族 5【登录
布局+4 面 / 教学布局+7 面+mm:ss 逐字 / Title re-pin + banner re-pin 1】
+ v3.46.0 V3-17d 多人/MOTD 族 4【Multiplayer 布局+步 / Join 布局+步+
ParseHostPort / Welcome codec + cap 拒收；Stub 2 删 = 净 +4；banner
re-pin 1】+ v3.47.0 V3-20 诉求批族 1【IndexTitleParse 6 面 + banner re-pin 1】+ v3.48.0 V3-21 诉求批族 1【MenuOpenTest 10 面 + banner re-pin 1】+ v3.49.0 banner re-pin 1【V3-21 续 读回修复零新增测试】+ v3.50.0 V3-22 诉求批族 5【MenuKeyboardTest 5 面 + banner re-pin 1】+ v3.51.0 banner re-pin 1【V3-23 混合带/高亮零新增测试——spine belt 在门臂执法】+ v3.52.0 后续批 暂停面板族 3【MenuPauseTest 布局门几何+宽窗钉/step 4 面/词表 3 面】+ v3.52.0 demo 重拍批⑤ V3-25 族 9【V325Demo 6：hint codec/拒收族/author/script 拒收/inject 零模拟/growth_speed 形守卫 + Growth pace 3】+ font +2 全重钉 0【既有 test_font 面 re-pin】+ 门 246 重拍批 ⑦ re-pin 5【door 块：atlas×2/FNV/census/sound，净零】+ 门 247 重拍批 ⑧ speed 族 3【SpeedWorldSpec 词表/闭集 + SpeedSerializeRoundTrip 缺省位级/speed-6 + WheelDebounceAndBundle 去抖/N 捆绑纯函数；PlayerNextSpeedCycle 6 档 + SpeedLabel x3/x4/x6 重钉】+ 门 250 重拍批 ⑩ mobs pin 族 1【MobsPinWorldSpec：scene 形 parse/absent 位级/fresh-save 拒收/strict bool 拒收族/五键闭集/serialize round-trip】+ v3.52.0 批⑪ day_length/seed 采纳族 3 + v3.53.0 demo 变卡批 ViewDistanceWorldSpec 族 1），`-Wall -Wextra -Wpedantic -Werror` 恒 0 警告；
  存档 format 33（V3-12c2 多人玩家态：players[] per-player 数组【root player + inventory/inv_grid 迁入 entry，entry 0 = primary 镜像】+ end_xp_entities 恒写【末地 orb 持久化】+ respawn 精确 float【≤32 int cell】；net 快照段 {particles/weather/spawn_counters/particle_break_counter/net_players} 仅 WELCOME 文档携、on-disk 省略；schema 其余与 32 一致）；
  存档 format 32（V3-10a 末地：dimension 词表按 format 分词【30/31
  二词，31 携 "end" = version lie；≥32 三词】+ end 段 {blocks,
  fluids,states} + end_entities 恒写 + endSeed 不落盘；schema 其余与
  31 一致）；format 31 = V3-11a 创造（player.creative strict bool
  恒写，pre-31 载迁 false，30 携键 = version lie 点名；schema 其余
  与 30 一致）；format 30 = V3-1 Phase B 下界维度（player.dimension 严格
  词表恒写 + nether 段 {blocks,fluids,states} + nether_entities 恒写 +
  派生 seed 不落盘；schema 其余与 29 一致，29 携新键 = version lie
  点名）；format 29 = V3-7 gzip 时代（schema 与 28 一致——编码与
  format 号正交，on-disk = 确定性 gzip 容器默认开【10B 头全钉 + raw
  deflate 6 + CRC32/ISIZE 尾】+ 加载魔数 `1f 8b` 探测零迁移 +
  `save.compression: "gzip"|"none"` 严格读【absent = gzip 用户定案】
  + 实测 6.3× 门档/5.4× 大档；28 = V2-13 床 respawn 恒写；27 = 附魔
  xp_seed+enchants；26 = XP；V2-14 蝙蝠 / V2-15 染色羊 / V2-16
  雪原 / V2-17 slab / V2-18 AO 均零 format【slab state = format 15
  states 机制；AO = 纯渲染 bake 入既有光 attribute】）；
  base19 锚 **225272 B**（679×744 WM tile 态——重锚谱系：179116 →
  178148【V2-10 门 181】→ 178676【V2-19 门 182】→ 179027【V2-11
  门 183】→ 224468【V2-18 门 190，AO 世界光照】→ **225272【V3-6
  门 200，填充感知雾 = base18 后首重锚：无输入视图盘缘截面雾化（20940
  px diff 全盘缘带 + 单调趋天空 0 违例），稳态位级恒等，fog-off ≡
  base18 三方闭环】**；门 184-189 = 结构免疫第 65-70 次免重锚；门
  191【V3-7】= 第 72 次 + 门 192【V3-1
  Phase A 门框】= 第 73 次 + 门 193【V3-8 手柄】= 第 74 次 + 门 194
  【V3-1 Phase B 下界】= 第 75 次 + 门 195【V3-2 Part 1 下界内容族】
  = 第 76 次 + 门 196【V3-4 netherite 材料链】= 第 77 次 + 门 197【V3-2 Part 2 下界深化】= 第 78 次 + 门 198【V3-3 下界 mob】= 第 79 次 + 门 199【V3-5 建筑内容族】= 第 80 次 + 门 201【V3-9 demo 回放】= 第 81 次 + 门 202【实机报障阴影缩尺】= 第 82 次免重锚
  【v3.0.0 banner = 第 71 次】——存档/门框/手柄/惰性下界/下界内容/
  材料链/下界深化/下界 mob = 渲染无关零像素【下界内容 = nether-only + 惰性下界；atlas
  16×16 幂二增长像素行恒等；材料链 = 纯物品内容不在默认热栏；下界深化 = nether-scoped 全维度门；下界 mob = 下界池 + atlas 空格零移位；建筑内容 = 水底生成不可见 + 生成内容不入 diff；demo 回放 = 三旗 absent 位级恒等（tap 判空分支 + demo 批零构造）；阴影缩尺 = 锚无 mob 从不渲染**）；PITS
  375-379 + **PITS 380**（spawn 成功行无 'pick' / 门场景洞穴密封 /
  CAVE config seed 归属 / bob diff 带色相审计）+ **PITS 381**（热栏
  key→RMB ≥0.15s / 活体掉落物品不可作终档断言 / 羊静止窗）+
  **PITS 382**（确定性音效 LCG 逐采样重建 = 静音/退化 wav 缺陷族
  13 件【音频门盲区】）+ **PITS 383**（stateful 块场景 journal 须
  states 条目【init 拒 = 输入静默丢失】/ cell DDA 半块全遮挡 =
  合并不可达【partial-aware 射线修】/ 临时插桩定界后移除重建）+
  **PITS 384**（e+1 索引越界【sign 数组 (e+1)/2 纪律】/ e 向 = 背离
  网格单元于顶点 + 面表 edgeA/edgeB 轴错配双实现交叉钉 / 重锚
  z-fight 换面白名单【单调变暗审计豁免上限 + 逐 px 留证】/ 门窗口
  679×744「y>600 = UI 带」启发式无效【实测 HUD bbox】/ 世界坐标
  手算 7 连错）+ **PITS 385**（gzip 容器可钉【zlib 封装 MTIME/
  XFL/OS 随版本漂移 = 手写 10B 头 + raw deflate -15 + 自算
  CRC32/ISIZE，解码侧头全钉】/ 本机 zlib 1.3.2 缺
  Z_DEFAULT_MEM_LEVEL 宏【命名常量 8】/ 存档双跑 RAW 恒等适用域
  = 无火场景【fires real-dt = savenorm 族】）+ **PITS 386**（portal
  框几何三坑【点火 = 面法向相邻格方向，aim 环格朝内面非内格中心 /
  站入脚位 cell 索引 vs 格中心差 0.5【框平面 z=−2 跨 −2..−1，脚 z
  须 −1.5】/ V3-7 起门脚本读落盘档须过 gzip 魔数 = UnicodeDecodeError
  0x8b 先兆】）+ **PITS 387**（g139 插桩器锚点随调用点形态演进【Phase
  B DimCtx 参数化断 STREAMING 锚 = PITS 317 loudly-fail 按预期触发】
  → 双形态锚 + 每 perf 树用自己 commit 的插桩器重建 + 改调用点前先
  grep 全部锚点）；**PITS 388**（timeout 包装 pid ≠ 子进程 pid【_NET_WM_PID 窗搜
  全败 = 输入臂 FOCUS-FAIL——游戏直跑 tp=$!】/ 短 hold 按键注册抖动
  【1.0 s W 比值 0.823 伪影 vs 3.0 s 0.403 真值——长 hold 稀释】/ 水
  放置守卫拒玩家重叠格【aim 几何须避自身 feet 格：yaw 0 射线 x 恒等
  → 第二行 + pitch 落位】/ 性能 A/B 不得与流送负载臂并行【300f 窗
  0.444→0.806 污染弃用——独占复跑】；**PITS 389**（门 QUIET 配置 mobs.enabled = false 是静默
  纪律【生成臂须 mobs-on 变体配置】/ sed 派生门脚本 OUT 目录未换 =
  PNG 落别处假 DIFF【cmp 前先验文件存在】/ spawn 行坐标正则须含负
  号【z 可负】/ maxMobs cap 吞后续尝试【1/31 权重 mob 只在首批抽
  中——环全清 = 陆地 pick 全失败 cap 不饱和 = 决定性】/ 传送落点 =
  portal 光 11 + 原点保护圈 = 生成压制位【下界生成臂用远离落点高原
  场景】；**PITS 390**（场景手术几何三坑：① demo 区表面 y=53——地下场景
  编辑【流体格落 solid 参考】load 拒 "cell occupied"【场景室放
  y≥55 参考 air 区】/ ② 开放水源漫溢【源水扩同层邻 air，无围堰池
  32→402 格】——密封池 = 满底 + 顶周围墙环 / ③ 发货世界程序湖
  ~30 块外 fluid-settle 编辑入档【x25-30 y34 level 6-7 确定性】——
  场景断言须自格 scoped 非全量计数；**PITS 391**（demo 门脚本六坑：① UI 批绘制序——addText/
  addQuad 追加进已冲刷批次 = 顶点永不消费【独立批自含冲刷】/ ② 截图
  = swap 后读 back 落后一渲染帧既有语义【放完态退出需双渲染才可
  捕获】/ ③ 录制带 --save = 槽 spec 被退出写覆写终态 = 闭环起点漂
  移【fresh 录制】/ ④ author 输出 = 输入基名 + .dmo / ⑤ g139 标记
  锚 gameplay 循环——新循环（回放）perf 树手工镜像 / ⑥ 暂停态 +
  --frames = 设计不退出【headless 退出仅 m_demoFrame ≥ total】；**PITS 392**（门日志 grep 假阴性：`mob spawn f` 等事件行 =
  MC_LOG_DEBUG——info 级跑 grep 计数恒 0 ≠ 事件未发生；事件计数
  断言须 --log-level debug 跑，或截图 crop 目检互补）；
  门计数 195（**V3-2/Phase C Part 1 下界内容族 v3.5.0** 门 195 全
  PASS：**D9 带修订 = 下界可航行**【编排者布局裁决：v3.4.0 实心岩板
  埋传送落点实证不可探索 → MC 下界废土形态 = 熔岩海 5-31 + netherrack
  台地 32-52【群系表面 = 台地顶】+ 空气空间 53-122 + 天花板 glowstone
  122 + 基岩顶 123-127；世界生成演进先例】+ 5 群系独立池【biomes_
  nether/，MC 比例 36/22/17/16/9，netherBiomeAt 克隆 + 独立盐，装饰
  门控数据派生旗】+ 12 新块【全 stateless，ancient debris 10 = MC 50
  的 /5 缩放先例】+ 3 矿脉 lattice 8 台地 only + 5 装饰【stem/basalt
  柱自 y53 可见 + per-cell blob】+ quartz 物品 + 2 配方 + **atlas
  16×8→16×16 幂二增长零移位**【像素行恒等 = 锚免重锚实证】+ **init
  fail-fast**【门内 S6 实证发现：surface 存在性/stateful 拒收从首传
  惰性前移 buildScene】；2617/2617（+35）；S1 ≡ 锚 + 白名单 4 键；S2
  双臂【传送空腔截图 ×2 恒等 + 观感实证 / 下界采矿 quartz 入库存 +
  PITS 7 续破 + PITS 377 磁力边缘实证】；S6 5/5 init 点名；详见
  `docs/archive/phase-3.5.0.md`）；
  门计数 202（**实机报障阴影缩尺 v3.12.0** 门 202 全 PASS：用户
  报障"阴影比 mob 大、落体时阴影角压高处方块 = 看似按阴影判
  落"——**探针定案物理 = AABB 质心规则**【一次性单测后撤：失接地
  = 身体中心恰过边缘 0.3000 = 半宽，MC 同款；blobShadow* 仅渲染
  消费】所见 = 1.5× 阴影半宽 0.45 > 身体 0.3 的落体瞬间视觉误导；
  **用户定案物理不动只缩阴影**：kMobShadowSideScale 1.5f → 1.0f
  【身体同宽足迹，玩家第三人称阴影同收拢】1 常量 + 3 重钉；2777/
  2777；结构免疫第 82 次【S1 ≡ base19——锚无 mob 阴影从不渲染】；
  S2 前后对比【2896 px = 3 簇地面阴影带 + 单调变亮 0 违例 + 天空带
  零 diff + crop 3× 目检同场景同羊同位】；性能 A/B 同档【changes-
  Applied 逐位 + 终档 savenorm EXACT】；PITS 392【DEBUG 事件行
  grep 假阴性】；详见 `docs/archive/phase-3.12.0.md`）；
  门计数 220（**V3-12c1 大厅/聊天/N 泛化/心跳 v3.30.0** 门 220 全
PASS【V3-12 收官相位 1/2——c2 = v3.31.0 门 221 断线恢复 + format 33
players[] = 矩阵全编号完成】：**N 泛化** = kNetMaxPlayers 2→8 协议
形【FRAME 的 u8 计数走】+ accept 窗 N 定形【首客 10s 阻塞 + 3s 窗
250ms 截止重试 + WELCOME 窗后统一 flush 同 N = lockstep 前提；窗内
拒收 = REJECT 点名续窗】+ 客户端全槽体【每机模拟每玩家——player 0
= 主机体各机本机构造】；**大厅** = 第三人称名牌【world→screen 投
影，三相机常量 game_local.hpp 共享单源，本地玩家无牌 = 第一人称缺
席】+ F3 第 22 行 players【"players N: host; name..." Latin 零新字
形，test re-pin 21→22】；**聊天** = T 切换【net 下 T = 聊天，教程
跳过 solo only D12 延伸】+ 活 pump 本地面【m_chatInputActive/
m_chatBuffer + frameText 累积 + frameBackspace + Enter 发送 + ESC
取消 + SDL 文本输入仅聊天期开】+ CHAT 包 type 7【slot u8, u16 len,
≤256B 客户端→主机重广播其余 + 本地 displayChat 8 行环 300f 淡出左
下浮层】+ Latin only 零字形【latinOnly 净化工具 net_proto.hpp 共
享】+ **打字抑制**【Input 可打印域 0x20..0x7e owner 机 FrameState
捕获前本地吞——typed 'e' 开背包面板 → 面板动作关文本输入 → 消息截
断 "hello gate"→"he" 门内捕获修；ESC/Enter/Backspace/功能键存活；
on 时清 held 键防卡键】+ 表现层结构不入哈希【textLen 恒 0 预留位保
持，CHAT 独立包型】；**心跳** = 屏障 stall **min 水印** 10s 点名
移除最滞后【anyProgress 健康同伴遮死者 = 永久死锁形门内捕获修；移
除后重基准】+ 客户端 waitPacket 10s 超时点名退 D2；**E 面板中继
修** = 门内捕获的真 desync 根【isLocal 门 = 客户端忽略主机玩家的面
板边沿——主机按 E 暂停 player 0 物理客户端不暂停 f570 哈希点名；修
= E/ESC 边沿全玩家处理【边沿 = 属主机物理按键经捕获中继全机对称】
+ 窗口/声音动作 localOwner 自门【&p == localPlayer()——远程玩家面板
状态是 sim，其窗口动作不碰本机指针/文本输入/声音】】；format 32 不
变 / sim 2 不 bump canary 4 EXACT / 偏离 D21-D23【D21 聊天表现层 +
D22 名牌第三人称 Latin + D23 accept 窗 N 定形】/ 大厅 MOTD 意念并
入 V3-17 主菜单项；2974/2974（F3 行 re-pin 既有面，c1 零新增单
测——CHAT codec 门臂 E2E 执法）；结构免疫第 101 次【S1 ≡ base19 逐
字节 ×2 + savenorm EXACT——聊天/名牌/F3 行/打字抑制全冷】+ canary 4
EXACT【E 修/打字抑制触碰 demo 路径【tutorial 有 E 操作】位级实证】
+ mobs-on 900f EXACT；**3P 锁步臂 ×4 批次**【host + 2 clients N=3
600f：三进程 net hash f0/f300 **跨批逐字恒等** 5894…/5b4f…【4 独立
批次同 digest = lockstep 最强形】+ 主机档 savenorm 跨批 EXACT + 零
desync；截图 RAW ×2 各进程至少一批全干净——Mesa 无头前缓冲读回竞
态纯彩块垃圾帧 = 进程轮换环境面 PITS 411⑥，权威 = 哈希 + savenorm】
+ **大厅截图臂**【--script 确定性视角：LMB 捕获 + mouse_move dx620
= yaw -88.8° 存档实证正对 +X 远程玩家 + C 第三人称 + F3，×2 RAW +
EXACT；OCR 实证名牌 "client" + F3 "players 2: host; client" +
"ThirdBack D 4"】+ **聊天臂**【xdotool T+type+Return 实打：双进程
日志 net chat[host]: hello gate 逐字 + 双截图 OCR 浮层 + 零 desync
+ 尾帧容错双 rc 0】；S6 八面复验【sim=3 假 HELLO / magic 破 / 变异
资产 / walk_speed 9.9 config / width 1024 window / --connect×
--save / --listen×demo / 端口占用 全 rc 1 点名】+ accept 窗 2 新面
【2 客窗内 → N=3 "slot 1 of 3"+"slot 2 of 3" / 单客 + 窗 3.01s 超
时 → N=2 续跑】；性能 A/B 同档【旧 = 1f2e10f v3.29.0 + g139 双树：banner 实证 v3.29.0/v3.30.0 + OW 900f 无输入：PERF-WIN 三窗 upd med 0.426/0.444/0.426 vs 0.399/0.402/0.497 同档 + render 0.495/0.480/0.433 vs 0.464/0.456/0.507 同档 + swap 15.6 同档 + changesApplied 9/3/1 逐位 + 终档 savenorm EXACT 零 format 最强形 = 大厅/聊天/N 泛化/打字抑制的 solo 路径（净面全冷 + 抑制旗 solo 恒 false）结构性零成本；净自成本（新树 mobs-off 600f）：solo upd med 0.472/0.424 vs 2P 主机 0.687/0.729 vs 3P 主机 0.736/0.402 = +~0.2-0.26ms/帧（per-player sim pass + per-remote 轮询/屏障 + socket，sub-ms 同档），render 0.452/0.525/0.561 同档 + swap med 15.5/14.9/14.6 同档【net 跑 swap max ~30ms = 屏障等待尖峰预期】+ 零 desync】；PITS 411【九
坑：accept 窗 250ms 单次静默即 break【c2 ~1s 后连接 refused 实证——
静默尝试须截止前重试】/ 首客 accept 超时 ms/s 混用【"no client in 10
ms" 实证——超时常量单位入名】/ 客户端 netAddPlayer(1) 硬编码【slot 2
缺体 SIGSEGV + f0 哈希 desync 孪生——人数泛化逐处 grep 硬编码
slot】/ E 面板 isLocal 门 = 主机玩家面板 desync【f570 实证——边沿全
玩家 + 窗口动作 localOwner 自门】/ typed 'e' 开面板截断消息【"hello
gate"→"he" 实证——文本输入期一切键边沿在捕获前裁决】/ Mesa 无头前
缓冲读回竞态【纯彩块垃圾帧进程轮换——权威 = 哈希 + savenorm】/ WM
平铺几何噪声【门臂 config resizable=false 钉 1280×720，D19 截图延
伸】/ 尾帧 send vs 对端退出竞态【broken pipe = named harmless——
finalFrame 容错】/ 屏障 anyProgress 死锁形【健康同伴遮死者——min
水印基准】】；详见 `docs/archive/phase-3.30.0.md`）；
  门计数 247（**v3.52.0 demo 重拍批 ⑧ = guide_palace 全修重拍 + 节奏族（门 247，12-01/03）** 全绿落树【15347f 04:16（v3.35 首版）→ **17899f 04:58 + scene time 0.68 + dmo speed 6 默认**：四改点全采【①塔去飞行 pass-first-place-later【角塔挡墙顶通路：pv10 北走撞 NW 塔坠地实证】②t2 A 外侧线连续化【11-30 裁决；v5 "内核异常带"复核 = 作者侧定案：NW 'w' 步入角块 (1,54,-11) 北面楔死 1485f + 西列墙顶线计划但 builder 在地面 + 朝西 'a' = 纯 +z 角块封死 = 物理阻塞；"振荡" = dmo 自带 ±41px hunting burst 6 组等幅反号对；内核逐事件精确忠实 k=0.0025 rad/px 算术级命中（−628px=+π/2.0000 / +389px dy=pitch−1.500000）+ pv6≡pv8 savenorm EXACT 并行负载下 = 内核 100% 无罪】③结尾广角【25m 拉升 + 30m 半径 360° 环绕 400f（100f/象限）+ fly-out/in + 平台内降落 + SE 落地 pin 不变——替 2.5m 贴墙近距航拍"宫殿啥样"缺口】④门洞 4 door 双层】+ v6→v6f 五轮测量驱动 probe（S1 入场 pin / 西列线 x1.17 / 东走线 x15.5 / SE 座位 −2.25 ramp 过冲吸收 / fall dwell / 门线 z1.0 1mm 楔根 / hold-1 穿透根）+ v6f 终态 11/11（104 块零 stray S1 净 0 / 终姿 d0.144 / time 精确）+ ×2 save RAW A==B + 空闲 0 静帧；**节奏族三轮裁决**【a) 120fps 烘 dmo 否决 = PITS 471（dt = 移动积分时间步：120fps 两发 SAVE RAW EXACT 自身确定但 ≠60fps，首分叉 f960 步行距离减半 + 门 0/4 + 流体 18 vs 10670）b) dmo world-spec `speed` 字段（growth_speed 先例逐字：scene 形 only strict 闭集 / absent=1 位级 / 消费 = 回放初值【CLI --demo-speed 保显式覆盖】/ 滚轮梯从字段值起 / 5 键闭集检 PITS 472）+ speed>1 ⇒ 演示循环 vsync-off 热循环【window.cpp:79 唯一 swap-interval site 现状 config-only；新 Window::setSwapInterval 运行时面 + 出口 restore；pacing-only sim 位级】c) 先决实测（DISPLAY :0 用户 session / eDP 1366×768 60Hz / BDW GT2）：demo 真实负载（1280×720 vd80+雨+运动相机）= 11.5fps render-work-bound ≈27.7min 任何 speed——用户 perf 1.2ms = 轻载面，双面对；d) **阶梯 {0.5,1,2,3,4,6} + N 捆绑**【整数 speed {3,4,6} = 每渲染帧 N sim 帧（render/swap 每 N 帧 PITS 474；pacing 公式零改自动双态）；2× 保热循环 / 0.5× 保容量面；**触摸板滚轮去抖**（接受步 sim 帧间隔 ≥9 窗内丢弃 PITS 475，demoWheelStepAllowed 纯函数单测孪生：5 事件/2 帧 = 恰 1 档、10 帧 = 2 档）】+ **确定性门 = 6× 全片 probe save 逐字节 ≡ 1× probe save（p18x/p18v RAW EXACT——机制命根判据）** + **呈现修**【scene 0.25→0.68 字节级手术（gzip 孪生 + json diff = /time 单字段）：黄昏 t1 (0.705-0.861) / 夜 t2 (0.861-0.017) / 黎明门 (0.083-0.110) / 白天巡视 (0.110-0.177 ⊂ [0.02,0.45])；save time 0.177194；B 侧车 [20,15535,17274]】；**本机墙钟表**（320×240 vd8 短窗 1800f）：1× 58.8 / 2× 90.0 / 3× 169.8 / 4× 222.2 / 6× 321.4 sim-fps【1× = 60Hz 封顶，2× = 热循环 >60，3/4/6 = N 捆绑线性】+ 6× 全片实跑 1318s ≈ 22min（13.6 sim-fps = 持续热节流态 PITS 473 双值报）；测试 **3043/3043**（+3：SpeedWorldSpec 词表/闭集扩 {3,4,6}/{3.5,5} 拒收 + SpeedSerializeRoundTrip 缺省位级/speed-6 + WheelDebounceAndBundle；NextSpeedCycle 6 档 + SpeedLabel x3/x4/x6 重钉）+ **canary 16 矩阵全 EXACT ×2 轮**【speed 字段轮跨树 8ae7ba3；N 捆绑轮跨树 = 含 speed 面 pre-bundle 二进制；canary 4 全 fresh 形 = 字段结构性不可达位级冷】+ **--list-demos 交叉检 OK**【length 17899 格式保真单行 / mm:ss = sim 时 04:58 不变】+ 落树【三件套 dmo 15671 B world {"name","speed":6,"type"} dts 1/60 位级 + timeline 2247 actions + fly_toggles + scene 0.68 + index 17899】；**开放项 = S1 挖净时间相关异常 PITS 476**【同帧同态（hit=0,54,-1 d1.623 逐字节同）LMB hold=1 夜态（pv14 time 0.25）断块成功 / 晨态（p17A time 0.68）未执行 = 当前树宫殿带 S1 stray (0,54,-1)，呈现修恢复轮首查】；src 面 7 文件（demo.hpp/demo.cpp/main.cpp/game.hpp/window.hpp+cpp/game_init.cpp——未 commit 归用户验收后）；PITS 465-476 十二坑）；
  门计数 246（**v3.52.0 demo 重拍批 ⑦ = guide_house 测量驱动建造重拍（门 246，11-28/29）** 全 PASS【18875f 5:14（v3.34.0 16c 首版）→ **17396f 04:49**，D2 施工序全重做保尖顶——**测量驱动建造编译首支：零手写坐标**【编译器生成全部瞄点/站位/走位 + 游戏当预言机（判据 = `--probe` 状态判据非像素）+ 逐拍审计对账；架构/门 R1–R7/走位 8 档表/推导细节全引 `docs/V3-26-BUILD-AUTHORING-ARCHITECTURE.md` §0–§24，phase 数字 = `docs/archive/phase-3.52.0-demos.md` ⑦】：**v69 终数** = 84 拍 | 审计 84 OK / bad 0 / stray 0 / FINAL missing 0 extra 0 + **sleep 三效果断言**【Slept 行 f6249 t0.9236 夜窗 / respawn = 床中心 (5.5,54.5,−5.5) / time 0.359611 = 睡后公式逐位——judge 断效果非 pose = PITS 454 封门】+ 终态 14/14【66 格层分 18/12/30/4/2 + demo 域零 stray【地下 107 = 场景动力学，零事件 control 逐格恒等】+ 7 teardown drops 逐个点名 + 守恒 83 = 65+7+8+3 + hp20/饥饿9】+ 空闲审计 max 静帧 **0f**（549 拍 @30f）+ **×2 RAW EXACT（457576 B）/ savenorm EXACT（3763 B，845/18/5/36）**+ **零级联证书 45/45**【后缀 claim vs v63 参照 max diff 0.0000 m——step-up 分支悬崖（PITS 455）的位级防御】+ **src canary 16/16 EXACT**【本批 9 个未提交 src 诊断面（--probe / hhaim / hhpos / 双输入路由扩展等）零 sim 实证——旧二进制 = worktree 619ca5f，4 demo × 树内 RAW+savenorm × 跨树 RAW+savenorm】；关键标本 = 悬挑 = 墙 / 负坐标列中心（409 族第三次）/ R6 池截断三现形 / 帧相位错配（(A) 整数帧 ledger max|signed| = 0.0000）/ 交互几何三门独立（bed gate b：reach 4.09 + clearance 全绿、脚距 3.157 > 3.0 仍静默 no-op）/ picker ∩ 可创作性；**v71 = 用户验收轮（装门装窗，11-29/30）**：84→**91 拍**、17396f→**19459f 05:24**、66→**73 格**（54:19+55:18+56:30+57:4+58:2）【审计 91/0 + FINAL 0/0 + sleep 三断言 + 终态 14/14 + 空闲 0f + ×2 RAW EXACT（524502 B）/savenorm EXACT + 零级联证书 25/25（idx 38..62）】；**door 木门新块**【数据驱动零核心：wood 族 / hardness 1.5 / drops door / 程序化 16×16 纹理（既有 138 tile 字节恒等）/ atlas [0,13] 空格零移位 179→180 禁扩 / 图标 = 块纹理回落惯例】+ 场景手术 +glass_pane×5(h3) +door×2(h4)（木板 83 不动，用户定案"直接初始就给"）+ 窗玻璃 5 拍插窗挖后/slab 前（ring 顶 feet-57 位级同族）+ 门 2 拍殿后拆净之后（底扇 (4,54,−4)→上扇 (4,55,−4) 经底扇 +Y；crown 不可瞄上扇）+ 守恒 83 = 65+3+2+13【5 窗洞 debris 装玻璃期被磁吸进库存 = 终态实体口径 magnet 化】+ canary example RAW+savenorm EXACT【door 内容面冷 = 结构免疫】；门内捕获 5 坑 = **PITS 460-464**【证书按相位切非 cell 切 / 门先装困 builder【封走道类块须验证后续工作区可达】/ 上扇 +Y only / 磁吸 debris 口径 / index 重序列化格式漂移】——**PITS 442-464 二十四坑**；测试 3040/3040【door re-pin 5 面净零：atlas×2/FNV/census/sound】；hh_* 工具族 + house 审计两工具本批入库，被取代 house scratch（house_plan/house_verify/demo_track/track_diff/hh61-62_regression + V13 build_guide_house.py）删净）；
  门计数 245（**v3.52.0 demo 重拍批 ⑥ = guide_regen 受伤与回血重拍（门 245，11-25/26）** 全 PASS【用户 4 轮实机反馈：①瞭望 12s→减半 ②「不要老是瞭望左右转，回血前后视角不需要动」= 去扫视 + P3 静止 ③「瞭望转向太慢加速一倍 + 一开始瞭望 10s 内完成」= P0 单向一扫 500f + 落地转向 195f ④「回血完成后静止很久」= P3 1400f→500f（末事件 tick2 + ~5s 确认）；18344f 5:05 → 2548f 0:42】：**beat 重排修 16b 隐藏 bug**【探针捕获：回血门槛 = 饥饿 ≥6（config regen_hunger_threshold）非「吃饱」18 → 原版顺序（摔→长看→吃）血在 f3600 吃面包（f4212）前回满 = 面包纯道具；重排 = 摔 → 落地即吃（tick1 落进食道后 18f）→ 静止看 tick2 → 收尾；教学 beat 的机制前置假设须探针实证（MC 印象不可信）】+ **落地 honest re-anchor (10.5,54,-10.087)**【v3.36 矢量走位模型 hold vs 16b pre-v3.36 pin -10.04 差 0.05m——跨版 pin 不搬运 PITS 436 续篇】+ 5 条动作面提示【受伤与回血/走下高台掉 2 颗心/吃面包回饥饿/饥饿满了会回血/回血完成——站/柱/摔/饱/够 缺字措辞规避】；3040/3040 沿用【零 C++ 变更——重拍批纯内容 + 工具】+ hp 轨迹探针【f750 18 / f1350 18 饥饿14 / f1530 19 饥饿19 / f1770 20 / f1800 20 稳】+ 终态钉【hp20/饥饿19/sat3/h0 面包×1/pos (10.5,54,-10.09) yaw 3.14 朝柱底/实体0】+ 空闲审计 max 静帧 0f【84 拍】+ S2 ×2 RAW/savenorm EXACT + 0 错；PITS 441 三坑【门槛探针实证 / landing pin 跨版不搬运 / 静止段长度纪律】）；
  门计数 244（**v3.52.0 demo 重拍批 = V3-24 批量⑤ guide_food 全链农耕重拍（门 244，11-25）** 全 PASS【用户 11-25 实机验收第一支后提 3 条本支诉求 + 重拍迭代中 2 条相机报障，banner 维持 3.52.0，逐支单独提交】：**①种植链体现**【场景字节手术 v2：16b 原 24 株预种麦全清（journal → air 空田）+ 5 格凸起泥土条 (7,54,0)+(8,54,-4..-1)（石→dirt——齐平版挖射线被邻石顶面遮挡门内否决）+ h0 预置 wheat_1×5（麦种 bootstrap：项目无野麦【worldgen/biome 零 wheat，wheat_7 只掉麦项、幼株掉 seed】= V3-16 prepared-start 先例）；demo 链 = 挖土 5【per-dig 驻留 150-240f 收粒——磁吸 2.5m 是范围非拾取距离】→ E 面板 5 轮 out（UX-7 一点击一配方）→ 条带放耕地 5【留空 = 结尾「下一代耕地已备好」面】→ 田北行 (2..6,54,-4) 种 5【南站位朝北 1m 平行射线——西站位 2m 射线被已种邻株 cross 块遮挡 x3/x5 静默不种】→ 生长观察【pace 6 约 50s 全熟，M 经验 pin = PLANT_LAST+3000 裕量 288f】→ 收割 5（1f tap）→ E 面包×3（16b 整堆 carry 范式——right-click 放 1/取半语义，初稿 once-carry 静默失败）→ 吃×2 → 饱了即收；18262f→9717f（2:37，用户第三轮砍吃完巡视）】+ **②生长加速**【新 dmo world-spec 字段 `growth_speed`（场景形可选 strict int 1..8，absent = 1 位级，fresh/save 形命名拒收，4 键超集拒收）：cropGrowthSteps/saplingGrowthSteps 尾参 paceFactor（ticks = 区间/pace 钳 ≥1 除零腰带；roll 值不变 = 高速档通过帧是基础档确定性超集）+ m_demoGrowthPace 会话态零 format + **sim 不 bump**【旧 dmo 无字段 = 位级；新 dmo 旧二进制 strict 拒收 = 门内 boot 实证；**门内捕获：serialize 初稿漏写该字段 = 前期全部「pace 6」参照跑实为 pace 1，M pin 整体作废重钉**】】+ **③逐 beat 底部提示**【新 demo 事件 kind `hint`（panel_click 16a 先例全链：词表 10 面 + strict ≤24 码点 + 字形安全 fail-fast【可打印 ASCII 或 kCjkGlyphs 成员，否则 init 命名拒收 U+XXXX——V3-20 title 先例】+ author 时间线映射 + net --script 命名拒收【40B 无文本字段】+ inject 出参【目标 Input 零触碰 = 模拟零面，出参缺失点名】+ replay 底部中线渲染【教学行同位，m_demoPlayer 门 = 结构免疫】）；**replay 期教学系统休眠**（runDemoReplay 置 m_tutorialEnabled=false——用户「底部按键提示按 demo 逐 beat 定制不用教学默认」；D12 扩展，会话旗零 format，demo 永不回写红线不变；跨树 canary 仅 2 支差 tutorial.id 一行 = 预期偏离记档）；10 条提示全在 471 字形表内（缺字措辞规避）】+ **④重拍中相机双修**【用户实机第二轮 2 条：「开始以及过程中很多视角旋转卡顿不够丝滑，可参考第一个 demo 修复」+「打泥土/按 RMB 放下都有视野突然改变的时刻，一下从面向方块变成侧边沿着方块」——**卡顿根** = sweep 50 步/600-1600f = 每 12-32 帧 12-13px 一阶（mining 验收口径 = 3 帧一拍：50 步/150f）→ sweep_gradual 默认 steps = dur//3（显式参数保留兼容）；**侧沿根双修** = a) walk_leg 走位前单帧 mouse_move 全量硬转到走路方向（最多 180°）+ beat 再转回目标 = 侧身走向目标两连甩头 → `walk_leg(face=...)`：平滑预转（2 rad/s 档）后**面朝目标行走路**（键 = 走路方向相对面朝 w/s/a/d 自动选——挖/放/种/收全程面朝方块 = mining 视觉语言）b) look_ground/look_point/place_at/place_ahead 单帧全量瞄准（19-58° 瞬间低头/甩头）→ 全插值（同 look_gradual 档），place 类 RMB 改瞄准落定 +25f；**附带结构坑** = 渐进瞄准改放置时序后 beat 帧计数落后 DSL cursor → 后续 beat 逐格压缩堆叠（末格耕地静默没放成 h2 余 1 实证）→ place 类 beat 后 `f = g._now() + N` 重同步】；3040/3040（+9：V325Demo 6【hint codec round-trip + 拒收族 7 面 + author 时间线 + script 拒收 + inject 零模拟面 + growth_speed 形守卫 8 面】+ Growth pace 3【pace1 位级 / 超集性质 / 钳 1】）+ author ×2 字节恒等 + S1 ≡ base20 247963 B ×2 + S2 ×2 RAW/savenorm EXACT + 终态钉【hunger 17/sat 11/hp 20 + h0 麦×1/h2 面包×1 + 网格净 + 田北行空 + 条带耕地×5 + 实体 0 + pos (6.58,54,-2.42)——麦粒×10 算术 = 5 株全 wheat_7（未熟株掉 wheat_1 会现形）】+ 空闲审计 max 静帧 0f【--screenshot-every 30 全长 386 拍零像素恒等段——户外太阳恒动】+ 生长视觉臂 beat sheet 12 拍 + canary 4 ×2 新树 RAW/savenorm EXACT + 跨树（tm_v351 v3.51.0）savenorm EXACT【仅 example/tutorial_fly 差 .player.tutorial.id 一行 = 教学休眠预期偏离；跨树 RAW 差 = 表现层时代差【第三人称 v3.52 后续批 + 教学行休眠 + Speed 行】sim 面全冷】+ solo 非 demo 跨树 RAW/savenorm EXACT + 性能 A/B 同档【OW 900f 三窗 upd med 0.689/0.477/0.484·0.736/0.679/0.619·0.623/0.630/0.629 vs 0.699/0.680/0.715·0.620/0.652/0.639·0.601/0.635/0.641 median 交错 + swap 14.9 同档】；PITS 440 十坑【齐平条射线遮挡 / 反向走跳残速 0.45m / 同排 cross 块遮挡播种 / E 面板 out 每点击 1 份 / 磁吸 2.5m 非拾取距离 / $((n+500)) bash 陷阱 ×2 / walk_leg 单帧 auto-face snap / 渐进瞄准 cursor 落后 / serialize 漏写 growth_speed / C++ raw string 定界符撞 JSON】）；详见 `docs/archive/phase-3.52.0-demos.md`）；
  门计数 243（**v3.52.0 后续批 = V3-25 4.0 预发布实机反馈：demo 固定第三人称近轨 + 主菜单 UI ×4 + 字体 +2 + ESC 暂停面板** 门 243 全
PASS【11-24/25 用户实机 6 条报障，4 代码批 + 1 文档批提交，banner 维持 3.52.0——
**①demo 固定第三人称 + 2.5m 近轨 + 录制 C no-op**【用户否决第一人称默认 +「4.0m
太远画面空旷」：runDemoReplay 初始化 ThirdBack + kDemoOrbitDistance 2.5f
（third_person.hpp 新常量，默认 4.0 不动）；录制 C beats = no-op
（handleUiKeys 排除 Replay，Record 保留 = 作者实况预览）；观众滚轮 = 速度梯
永非缩放 = 距离恒——后视角 aim = 玩家基视角原文（前视翻转仅 ThirdFront，
Replay 已不可达），录制编排位级重放 = 仅渲染相机动；**表现层证明 = canary 4 ×2
RAW + savenorm ≡ 第一人称时代存档 EXACT（sim 零触碰）**；唯一正面段例外
guide_night f10899 = 批量重拍时按第三人称口径重做】**+ **②主菜单 UI
×4**【教学条目宽窗居中 = 行 rect 固定 x=60 → (w−333+1)/2【60 = 453 锚定宽恒等
值，锚定几何不变 + 853 宽回归钉 x=260】；设置页返回钮 = 控件 id 33【0.92h
保存下方 70px 同款，ESC 双通路不变——六页唯一无可见返回收口】；子页操作按钮
字号统一 1.5【开始/保存/返回/创建游戏/加入游戏——「保存和返回字号不一致」根 =
kMenuItemScale 2.0 误抄，标题页五项保持 2.0】；首页全景平移减半 = m_menuFrame
1px/帧 → 1px/2 帧【171s/圈，帧锁定纯函数 ×2 RAW】】**+ **③字体 +2
停/暂**【代码点序插入（停 0x505C cell 177 / 暂 0x6682 cell 342）+ 后缀 re-cell
（≥0x505C +1 / ≥0x6682 +2——11 个后位锚全重钉）；atlas 256×2272 不扩
（NEW_CJK_MAX_CELL 563→565，566..567 尾 2 格 headroom）；字形安全措辞核证
【已暂停/继续/保存退出全在 471 表，并/菜/休息/憩缺 = 规避】；FNV re-pin
f5c00ef99dad4594 = PITS 439 面【项目 fnv1a64Hex 的 basis 1469598103934665603
是 17 位历史变体（标准少一位），net assetFNV 用标准 basis 两套并存——一切
历史 pin 皆出 17 位函数，标准算法手算 = 假 FAIL】】**+ **④游戏内 ESC
暂停面板**【solo 指针自由 ESC = 开/关（双击形：首 ESC 释镜在 update 原文位级，
次 ESC 开面板在 loop）；已暂停 @2.0 + 继续/保存退出 @1.5（kMenuPauseTitle/
ResumeLabel/SaveQuitLabel 词表单源 + 布局/step 纯函数 test 孪生）；0.55 暗帷
demo 面板孪生【自含 UiBatch，主 2D flush + 3D cube icons 后/tooltip 前同位
flush】；**暂停 = 模拟全冻结**【skip update/net 钩子/record/m_frameCount——dt
块先行 = lastFrame 保鲜恢复无跳；世界 + 帷 + 面板仍渲染】；继续 = ESC 或
点击【点击恢复**立即重捕获指针** = MC 回游形免二次点击】；保存退出 = 原退出
路径（loop 尾 writeSave 单收口，rc 0 + 存档）；**联机 ESC = 遗留直接退出保留**
（锁步不能停，偏离记档——m_gamePaused 结构上不可达）；死亡/面板开/指针捕获期
三门前置全不可达（escFree）；会话态零 format【m_gamePaused 不入档 = demo 暂停
同款偏离】】；**门 243**：3031/3031（+3 MenuPauseTest 布局/step/词表）+ **冻结
证明**【暂停中相隔 2s 墙钟两帧活捕 RAW 恒等（sim 冻结权威）+ 对照（未暂停）
运行同墙钟偏移全帧 diff mean 138】+ 保存退出臂【rc 0 + 存档 766 B + 日志点名】
+ 继续臂【恢复日志 + 准星实证 + f300 干净退出 + 存档 1057 B > 766 = 恢复后
模拟推进】+ net 客户端臂【ESC = 遗留退出零暂停】+ S1 ≡ base20 247963 B
【字体 re-cell 像素惰性免重锚——atlas 尺寸不变 = v-UV 不变】+ canary 4 ×2 RAW
+ savenorm ≡ 第三人称时代参照【字体/暂停零 sim 影响】；PITS 438 两坑【①xdotool
ESC tap 在 SDL grab 态产生 ~0.6s 伪重复 KEYDOWN（keyup 被吞 = 键「按住」
auto-repeat）→ 门臂不得假设 tap 数→状态映射，drain 1.6s + 日志尾态校验 +
重对齐 ②click --window 合成事件（XSendEvent）SDL 不收 = 点击静默落空 →
mousedown/mouseup 无 --window XTest 硬件形】；详见
`docs/archive/phase-3.52.0-followup.md`）；
  门计数 242（**V3-24 4.0 预发布 demo 检查：guide_mining 重拍试点 + 检查缝 + demo 相机双修 v3.52.0** 门 242 全
PASS【11-20/24 用户实机诉求批：①「demo 里什么也不做的等待时间没意义——需要
一直做事直到任务完成」②「旋转镜头一卡一卡的」③「视角切换太突兀（砍树换层
一下跳、180° 转身一帧转完）」④「第一视角有时离前面物品很远，按 C/转镜头后
旋转很奇怪」+ 面板错误日志（f4528/4553/4578「panel is not open」）】：**①
重拍纪律**【空闲审计 = 每支 >3s「无输入 ∧ 相机静止 ∧ 无世界变化」段 = FAIL；
mining 3:09 (11387f) → 3:01 (10889f) 最大静帧 22.5s → 2.7s：杠杆 = 并行/裁剪
（砂 2 串行熔 1380f 冻结 → 单炉单砂【场景字节手术：sd (8,55,-5) 移除——fire
real-dt 面无法字节再生 = PITS 437】+ 结尾 15s 站桩 → 3s）+ 填充（熔炼强制
10s 全程画面：缓扫炉火 → 开炉看进度条 → 10s 取玻璃）；批量 9 支口径 = 试点
用户实机验收后推行】+ **②平滑纪律**【sweep 12 步楼梯（每 0.2s 跳 19–34px）→
50 步（每 3 帧 4–8px）+ DSL 新增 look_gradual/face_gradual（≤3 帧一拍）两档：
动作重瞄 2.0 rad/s 钳 [0.15,0.6]s（真人挖矿转头）/ 编排转身 0.6 rad/s 钳
[0.5,1.5]s（180° 电影感）——单一档初稿把矿排 11 格 90° 重瞄全撑 1.5s =
3:26 比原版还长 = 门内捕获；v3.36 行走模型漂移 → 旧脚本 4 waypoint 断轴对齐
重拟合【落点 0.03–0.09m > 0.05 容差，PITS 436】】+ **③检查缝**【--
screenshot-every <N> <dir>（周期截图 = beat 一次全跑，验证 11 遍/支 → 3 遍，
~5 min/支）+ --demo-speed <0.5|1|2>（观众滚轮梯 CLI 孪生，pacing-only 任意倍
率同终态实证 1×≡2× savenorm EXACT；**2× vsync-on 不提速** = 60fps 封顶，真
提速 = vsync off 热循环）+ S6 六面 rc 2【speed 无 --demo / off-ladder / N<1 /
×--panorama / ×--demo-author / 菜单形 run】】+ **④demo 相机双修**【A = 观众 C
移除 + 真轨道：观众 C 与录制的 C 事件**共写 m_cameraMode**，且 aimForward()
的 REPLAY 分支对 ThirdFront 施加 V2-1 前视翻转——**观众 C#2（正面视角）把
demo 玩家注入交互的射线整体翻转 180°** = 下一个容器 RMB 开面板落空 →「panel
is not open」级联（用户 f4528 三条 = P8 木棍段；T2 复现 = vsync-on + 用户同
款操作 C+鼠标+W，首错同帧 4528 共 41 条；14 支 dmo 扫描：10 支 C 后零交互 /
4 支 C 后交互 = 录制序列自身【模式由录制 C 重建 = faithful 回放不受影响】）；
「第一视角离前面物品远」= 观众 C 循环到第三人/正面视角观感；「旋转很奇怪」
= 观众轨道 base+offset 相对式【重拍后玩家持续平滑转身 → 用户整个相机被带着
转】→ 真轨道（角度 = 会话绝对，首次输入从当前基视角连续初始化 m_demoOrbit-
Active，其后用户独占——文档「自由 orbit」语义终于与实现一致）；双 Input 隔离
实证无泄漏【1× 实速 W-only / mouse-only / 无输入 三跑 f4000 存档 pos/yaw/
pitch 全同】B = 热循环墙钟双击窗：面板双击收集窗（CRAFT-7 0.3s）+ Space 双
击飞窗 solo 读 nowSeconds()——2×/vsync-off 热循环（每 sim 帧 ~4ms 墙钟）把
dmo 的 50f 同槽左键对（0.83s authored）压到 0.2s < 0.3s = 收集误触：carry-
place-merge 在单格配方（木板）结果等价幸存，在 8 格环配方（熔炉）= 收集吞掉
全部已放格 → 产出 0 → P11 起级联（C1 复现 = 2× novsync 无交互 9 错，P10 静
默腐化）→ REPLAY 两窗改读 m_simTime【demo-dt 累积 = 速度无关 + 确定；
record/solo-live/net 原样 R2 位级】】；3028/3028【banner re-pin 1 零新增】+ S1
菜单重锚 base20 = v3.52.0 标题 247610 B【config_s1 679×744 重建 + defined
mouse (10,10) + ×2 RAW 逐字节 + 槽不创建】+ mining 重拍臂【author ×2 字节恒
等 + S1×2 RAW+savenorm EXACT + S2 终态钉 ALL PASS【h0 煤2/h2 铁1/h3 棍3【8
制作−2 镐柄−3 燃料】/h4 镐 dmg11/h5 板9/h8 玻璃1/表(5,54,-7)+炉(4,54,-7) 全
空【3 棍 15s 燃料 < 22s 炉运行 = 烧尽】/实体0/time 0.4025】+ 空闲审计 max
161f (2.7s) PASS】+ T1（2× novsync 无交互）0 面板错【修前 9】+ T2（用户同款
操作）0 面板错【修前 41】+ canary 4×2 新≡旧（tm_v351 = 36d43c6 + g139）树内
RAW + 跨树 RAW EXACT ×4 + savenorm EXACT ×4【无输入 = 观众面全冷 + replay 窗
无双击对 = 结构免疫】+ mobs-on 探针（用户默认 config 面）实体 0/hp 20；
PITS 434-437 四坑【观众 C 碰撞 + 前视翻转 / 热循环墙钟双击窗 / 行走模型漂移
waypoint / 场景 fire real-dt 字节手术】；详见
`docs/archive/phase-3.52.0.md`）；
  门计数 241（**V3-23 用户实机诉求续：全景 overlap 混合带（周期性结构根除）+ 选中高亮加强 v3.51.0** 门 241 全
PASS【11-13 用户第三轮实机 2 条反馈：①「主菜单全景左右各平移一整
圈，接缝仍看得出。你需要的是生成时就考虑周期性，最左边、最右边的
场景是可以接起来的」②「菜单选择的项，背景只是透明变了？感觉不够
明显。可以再突出一下选中的」——**V3-23**（11-13 用户实机诉求入表，
V3-18~22 先例）】：**①周期性 = overlap 捕获 + 边界混合带（结构解，
零调参）**【诊断三步（门内实证）：a) v3.50 的 45° 水平 tile 精确后
残差 = tile 边缘列恰在视锥裁剪面（fragment 部分覆盖 AA——边界梯度
1.7x 系统偏高）→ overlap 捕获：每向渲染 **48°**（kPanoramaHfov-
RenderDegrees = 45 + 2×1.5° margin 具名）取中央 **600 px**（keep =
640·45/48 整除，static_assert 钉非整数 keep = 亚像素重采样接缝复现
的红线）——strip 4800×360 每列来自视锥内部；b) overlap 后互相关
无偏移但 wrap 处高对比内容仍可读 → 试 **yaw minimax 旋转调参**两连
否决：成本函数符号反【初稿 16.8° 实渲 wrap 64 百分位】+ **前景视差
破循环平移模型**【28.2° 的 1D 剖面预测最差 42 百分位，实渲反升 88
——密林近景树在 yaw 旋转下的横向位移 ≠ 远景云，剖面循环移位只对视
差可忽略内容成立】= 全方位高对比场景「旋转避开边缘」无解（8 条边
界总撞上硬边）；c) 最终根因 = **亚像素相位**：同一条边界射线在两
tile 的像素网格落点差半列——软内容无感，**硬边缘（云边/岩边/树影）
读成 1px 台阶 = 用户所见接缝**（显示面探针 wrap 屏位 0.0 差 =
GL_REPEAT 无驱动级错位，残差全在生成面相位）**；修 = 边界混合带
kPanoramaBlendHalf 12：每条边界【7 内部 + wrap】两侧各 12 列 = 24
列混合——strip 原列（on-grid 采样）× 邻 tile 对**同一射线**的渲染
（overlap margin 的 half-phase 采样，四列面 608+j/8+j/620+j/20+j）
线性混合，α 跨带 0.02→0.98：**同相机同射线仅差亚像素相位，混合 =
硬边 1px 台阶成真抗锯齿斜坡，无特征区 = no-op**（α 端点 0/1 = 原列
C0 连续）——任何场景/种子/边界方位结构无缝；**门断言 = spine
belt**：8 边界列对对比度 ≤ 1.5× 邻域 ±15 列中位数（局部尖峰带——
绝对对比度百分位是假 FAIL 源：合法内容边缘可近边界）；wrap 区剖面
5-9 全平 + 8× 目检连续实证】+ **②选中高亮加强**【kHoverBar 白 α
0.12→**0.30** + **3px 橙色（kSelected 1,0.82,0）左缘竖条**——
addHoverBar 单点六页全生效，零字体；S1 无输入锚不受影响（sel = -1
无条）】；3028/3028【banner re-pin 1 零新增——spine belt 门臂执法】；
S1 重锚 base20 = v3.51.0 混合带标题 247594 B【f60 无输入 ×2 RAW
逐字节 + defined mouse (10,10) + 槽不创建；背景 = 4800 带 uSpan
0.125→0.1333 + 混合带】+ 周期臂【**spine belt 8/8 PASS**：边界对
7.2/7.1、6.2/7.0、9.3/7.3、9.0/6.9、7.0/6.7、8.8/7.4、6.8/6.3、
7.7/8.2 全 = 邻域中位水平（v3.50 的 wrap 88 百分位硬边消失）+ 覆盖
臂相邻 tile 必异 + 无滞后 WARN + ×2 字节恒等 + ≡ committed 2676910
B + 内容带顶 [156,196,236] 天空蓝/底 [71,102,66] 绿】+ 键盘臂 ×3
×2 RAW EXACT【a 无输入 / b Down×2+Enter 多人 / c Down×3+Enter+Right
设置行——新高亮像素 re-pin + 各臂 vs 标题 diff 非零】+ menu-open 臂
回归 ×2 RAW + S6 三面 rc 2 命名拒收 + canary 4×2 新≡旧（tm_v350
v3.50.0）树内 RAW + savenorm + **跨树 RAW EXACT ×4**【改面 = 全景
生成器（--panorama 一次性）+ 菜单渲染（demo 绕菜单）= 结构免疫】+
性能 A/B 同档【OW 900f 双侧 g139：new upd med 0.674/0.740/0.673 vs
old 0.766/0.788/0.678 median 交错入带 + render 0.830/0.923/0.891 vs
0.885/0.941/0.891 同档 + swap 14.8-14.9 同档 + changesApplied 9/2/1
逐位 ×2 + **终档跨树 savenorm EXACT** = 混合带仅生成期 CPU、运行时
零成本（资产 = 静态 PNG）】；PITS 433 两坑【①亚像素相位缝【治相位
不治方位——混合带结构解 + 绝对百分位断言否决】②旋转调参两连否决
【成本符号反 + 前景视差破循环平移】】；详见
`docs/archive/phase-3.51.0.md`）；
  门计数 240（**V3-22 用户实机诉求批 3：全景定格布景【周期性 +
全内容】+ 菜单键盘操作 v3.50.0** 门 240 全
PASS【11-13 用户复验 v3.49.0 报障「接缝还在，不只是树对不上，草地
也对不上——拼接的地方两张图的场景不一致，存在割裂；我要的周期性 =
拼接后场景连续，两边看不出接口，像无穷无尽的场景；草地树木天空云
朵齐全 + 动物 + 主人公 + 末影龙 + 离得远一点拍」+ 新诉求「菜单键
盘：方向键/WASD/Enter」——**V3-22**（11-13 用户实机诉求入表，
V3-18/19/20/21 先例）】：**①周期性 = 45° 水平 FOV 的真正 tile
精确**【**TDD 前置复现** = v3.48/49 的 45° 喂给了 Mat4::perspective
的垂直首参【mat4.hpp 明写】——640×360 tile 实际水平 72.7°，8 向跨
581.8° = 每向重叠 27.7°：每个拼接处场景回跳 27.7° = 用户所见「草
地树木都对不上」；门 238/239 的 ≤40 绝对值接缝带双漏【回跳落雾区
/同质地形量级可混过】= 门盲点族；修 = kPanoramaHfovDegrees 水平
具名 + effectiveRenderVFovDegrees() 垂直孪生【2·atan(tan(h/2)·
H/W) = 26.24°】+ m_panoramaHfovDegrees 覆写面【-1 = 70° 垂直位级】
双消费点式不变 + 帧几何重定【+30 高度 / pitch −0.08 rad：帧顶
+8.5° 天空带【云 + 龙】/ 帧底 −17.7° 近地带【草/树/动物/Steve】】；
**新断言 = 边界梯度 vs tile 内参考比 ≤2x**【max 15.1 vs 8.7 =
1.7x PASS——27.7° 回跳面 = 5x+ 执法带，绝对值带降级辅助】】+
**②定格布景 = committed scene + 帧 0 程序布景（全确定性，进程一次
性永不入档）**【mk_scene ring 面：cheb 方盘每列 1 air 编辑强制生成
±48 chunk 列 = 9409 列【**radius = chunk 列单位**——初稿按块 = 48 块
仅 3 chunk 小贴片全帧纯天空捕获 PITS 432④】= 雾端 min(1000, 48×16)
= 768 块远景地平线；center: "spawn" 自引用】+ **--panorama-scene
\<name\>** seam【GameArgs + 解析 + 单独 = 命名拒收 + init 存在性
拒收 + buildScene 前置位】+ **同步列烘焙 meshLoadedColumns()**
【--panorama 一次性面：静止相机不扩流送【kStreamTriggerDistance = 1
贴边 engage——5000 帧预热 6 分钟零网格捕获 PITS 432②】+
loadedColumns 镜像 ≠ 世界 chunk map【scene ensureColumn 列 49-of-
9400 缺失——draw pass 恰遍历镜像：世界权威枚举 + 镜像回填
PITS 432③】+ MeshJob worker 本体逐字主线程化【3×3 快照 + 原
ChunkMesher + integrate 落地 + updateChunkMeshes 单遍上传】】+ 帧 0
程序布景【**Steve = 第二玩家**【netAddPlayer(1) solo 直调——不碰
net 成员实证；local body 第一人称 skip = 非 local 才绘；立相机东偏
110 块 surfaceHeight+1——**池锚 primary = 瞭望正下方 −90° 出帧捕获
PITS 432⑤**】/ **动物群** spawnPanoramaMobs【sheep/cow/pig/
chicken 4 只 + 每 index 黄金比例盐隔离流 + 无坠伤】/ **末影龙**
spawnPanoramaDragon【spawnDragon overworld 孪生 + **无回调静默飞
行**【shoot/breath/growl = End 玩法接线，全景不设 = AI 守卫 no-op，
流契约 ambient 1 抽/帧零变化】+ **锚定相机**【初稿 feet 相对 = 龙在
+30 相机下 15 块出帧捕获】东偏 150 高 15 = 仰角 4.8-7.1° 天空带】
+ 300f 帧锁定布景预热 = 轨道弧/落位确定性】+ 资产 2814425 B【×2
字节恒等 + ≡ committed】+ **龙入镜实证**【天空带唯一暗簇扫描 24×
11 px @ x4152-4175 y12-22】；**③菜单键盘 = 统一 m_menuSel**【4 新
方向键 GameKey【G 后插入，FlyToggle 保枚举尾；mapKey SDLK_UP…；
**玩法零消费方 = demo/net/sim 位级根**【FrameState u64 掩码宽度不
变 + demo 词表 +4 名仅 author 面】】+ menuMoveSel 纯函数【wrap +
首按进入 + clamp——test 钉】+ 鼠标 hover 每帧同步 sel【17c 派生面
改状态面】+ 页/tier 切重置 -1【**零像素腰带** = S1 无输入锚恒等
面】+ 渲染 = sel 驱动白条六页【click 面 = hover 原样——鼠标路径位
级】+ 语义：Title/多/加 Enter 激活 sel / Login {开始,返回} 条【Enter
恒 = 开始 17c】/ Settings 行选择 + **Left/Right = Dec/Inc/Toggle**
【Enter 恒 = 保存 17b】/ Tutorial tier1 Enter/Right 进章 + tier2
Left 回章【coop 拒收带不变】+ **WASD 文本期门控 / 方向键恒可
用**【打字 'w' 不移动——TEXT_INPUT 域外零冲突】；3028/3028（+5
MenuKeyboardTest 10+4+5+9+5 面 + banner re-pin 1）；S1 重锚 base20
= v3.50.0 布景标题 247705 B【f60 无输入 ×2 RAW 逐字节 + defined
mouse (10,10) + 槽不创建；旧锚 diff 367500 px 72.7% = 全背景布景
替换诉求论证】+ 周期臂【边界梯度 1.7x ≤ 2x PASS + 覆盖臂相邻 tile
必异 + 内容带顶 [157,197,236] 天空蓝 / 底 [69,101,60] 绿】+
**键盘臂 ×4 ×2 RAW EXACT**【a 无输入标题 / b Down×2+Enter 多人 / c
Down×3+Enter+Right 设置行 / d **s s Enter = b 像素恒等**【W/S ≡
方向键最强孪生形】+ 各臂 vs 标题 diff 非零】+ menu-open 臂回归 ×2
RAW + S6 三面 rc 2 命名拒收【bogus / ×demo / --panorama-scene 单
独】+ canary 4×2 新≡旧（tm_v349 v3.49.0）树内 RAW + savenorm +
**跨树 RAW EXACT ×4**【demo 路径位级——方向键玩法零消费 + 全景 =
--panorama 一次性结构免疫】+ 性能 A/B 同档【OW 900f 双侧 g139：
new upd med 0.392/0.579/0.598 vs old 0.622/0.644/0.653 median 同档
【old win1 swap max 15322ms 一次性 OS 停顿先例】+ render/swap 同档
+ changesApplied 9/2/1 逐位 ×2 + 终档跨树 savenorm EXACT = 全冷
结构零成本】；PITS 432 五坑【①perspective 首参 = 垂直 FOV【绝对值
接缝带双漏】②静止相机不扩流送 ③镜像 ≠ 世界 chunk map ④ring 半径
单位 = chunk 列 ⑤布景锚定 = 相机相对】；详见
`docs/archive/phase-3.50.0.md`）；
  门计数 239（**V3-21 续：全景读回滞后修复 v3.49.0** 门 239 全
PASS【11-13 用户复验 v3.48.0 报障「接缝还在，背景两边的树木被截断
展示」——用户诊断直指内容级缺口；**TDD 前置复现** = 旧环带 tile 1
== tile 0 全 640×360 像素恒等（mean abs 0.0）+ 新 tile5/6 == 旧
tile6/7 逐位 0.0 实证】：**根因**【项目零 glReadBuffer 调用——双缓
冲上下文默认读缓冲 = GL_BACK，renderPanorama 旧序 render → swap →
read 使每次读回 = **上一帧**：tile 0 ← 预热帧【恰 = view 0 相机】、
tile 1 ← view 0、…、tile 7 ← view 6 = 环带 [v0][v0][v1]…[v6]，
**view 7 的 45° 场景缺失** = wrap 处同一棵树劈两半不闭合；门 238
未捕获 = ×2 字节恒定【Mesa 行为确定】+ 列差接缝带【滞后产物仍合
法场景】双双失效 = 门盲点族**】+ **修 = 读回时序 render → read →
swap**【swap 前读后缓冲 = 刚画完的帧，呈现竞态出捕获面；take-
Screenshot swap 后「落后一帧」既有语义 PITS 391② 独立不动】+
readFrontBuffer 头注释如实化【默认读缓冲 + 两种时序分面】+ in-code
相邻 tile 像素恒等 WARN 腰带【防御纵深】+ **门臂新增角度覆盖断言**
【相邻 tile 必异 mean abs < 0.01 判 FAIL——环带类资产须断言覆盖不
止连续性】；资产再生 401 KB【tile 0 位级不变 0.00，tiles 1–7 前移
一格；wrap 区目检两半互补截断树消失】；3023/3023【banner re-pin 1
零新增测试】；覆盖臂【tile 差 8.06/13.50/15.59/9.82/3.68/2.04/3.23
全 > 0.01 + wrap 对 4.64 正常梯度 + 边界带 [11.5,4.1,10.8,28.0,
1.9,2.1,3.4,4.6] 28.0 = 雾-地形高对比目检零跳变 + 无 WARN】+ S1
重锚 base20 = v3.49.0 全景标题 47967 B【×2 逐字节 + 旧锚 diff 73 px
= 版本行有界【PITS 426② 菜单期逐版重锚先例——cover-fit 可见窗未含
v7 区】+ 槽不创建】+ 全景臂 ×2 恒等 + ≡ committed + menu-open 臂
×2 RAW + S6 两面 rc 2 命名拒收【v3.48 面位级回归】+ canary 4×2 新
≡旧（tm_v348 v3.48.0）树内 RAW + savenorm + **跨树 RAW EXACT ×4**
【改面仅 --panorama 捕获序 = demo 路径全冷位级实证】+ 性能 A/B 同
档【OW 900f：new upd med 0.652/0.604/0.596 vs old 0.576/0.596/0.592
median 交错入带【old win1 render max 9.99ms + swap max 14638ms 一
次性 OS 停顿先例】+ changesApplied 9/3/1 逐位 ×2 + 终档跨树
savenorm EXACT = 零世界面结构零成本】；PITS 431 两坑【swap 后读 =
上一帧【GL_BACK 默认读缓冲 + 环带覆盖门臂纪律】/ 门的视觉验证须到
内容完整性【用户诊断 = 内容级缺口】】；详见
`docs/archive/phase-3.49.0.md`）；
  门计数 238（**V3-21 用户实机诉求批 2：全景接缝 + 菜单 demo 返回 v3.48.0** 门 238 全
PASS【11-13 用户实机 2 条反馈（v3.47.0 全景/教学首用）——**V3-21**
（11-13 用户实机诉求入表，V3-18/19/20 先例）】：**①全景接缝 = 45°
tile 精确**【根因 = 游戏 FOV 70° × 8 向 = 560° 内容，pan 在 360° wrap
= 200° 跳变 = 用户可见硬接缝；kPanoramaFovDegrees = 360/8 具名 +
render FOV 覆写面 m_panoramaFovDegrees【-1 = 70° 位级红线】+
effectiveRenderFov() 双消费点【投影 + drawSkyObjects 像素换算】；
资产再生 384 KB【×2 字节恒等 + ≡ committed】；门臂 = 环带 tile 边界
mean-abs-diff 带 max 28.1 ≤ 40 PASS【亚像素边缘位移域，拼接错误
100+；28.1 = 雾-地形高对比边界目检零跳变】】+ **②菜单 demo Q 返回
教学菜单 = 进程干净 re-exec**【架构裁决：回放需场景初始态，就地重建
世界 = 无先例大重构（buildScene 3300+ 行）超诉求批——re-exec 恒得
fresh 场景 + ~2s 重载形（MC in-process level reload 同款代价）；
--menu-open <page> 封闭词表深链 seam【title/login/multiplayer/
settings/tutorial，Join 子页 = 多人页内部态永不 boot 页；menuOpen-
Page() 纯函数 test 钉 5+5 面；九形 bypass 旗【--demo/--record/
--demo-author/--listen/--connect/--script/--new/--panorama/--list-
demos】互斥 rc 2 命名拒收】+ m_menuDemoReturn【run() menuExit 2 置位】
+ m_demoQuitByAudienceKey【回放 Q 键分支置位——窗口关闭 = 进程退出
形不变】→ execRestartToMenu【teardown 序 = 池 drain → 音频 → 窗口/
SDL → execv /proc/self/exe【argv[0] 相对形腰带】；--config/--save 透传
+ --frames 丢弃；save/record 跳过 = 观察红线（返回 ≠ 写档）】；
**CLI --demo Q 行为零变化**【m_menuDemoReturn 缺省 false = 位级红线
canary 实证】；demo pacing = 录制机 dt【20fps 录制 guide_nether 1×
≈ 9 min——门臂 2× wheel【一次滚动 = nextSpeed 前进一档】+ finished
日志行轮询后 Q】；3023/3023（+1 MenuOpenTest 10 面 + banner re-pin 1）；
S1 重锚 base20 = v3.48.0 全景标题 47961 B【f60 无输入 ×2 RAW 逐字节 +
旧锚 diff 188762 px 37.4% = 全背景诉求论证 + defined mouse (10,10) +
槽不创建】+ 接缝臂 + menu-open 臂 ×2 RAW + S6 两面 rc 2 命名拒收 +
demo 返回臂 ×2【banner 计数 ×2 = re-exec 判据【X 窗 id 复用不可作数】
+ 日志链路 finished→quit→return→tutorial launch + 重启菜单 import 活捕
留证【活捕 ≠ 帧锁定截图——pan 相位随墙钟，状态确定性由 menu-open 臂
帧锁定截图执法 PITS 430③】】+ canary 4×2 新≡旧（tm_v347 v3.47.0）树内
RAW + savenorm + **跨树 RAW EXACT ×4**【零字体 = v-UV 不变，门 237 文本
边缘白名单不复发 = 一次性门面终结实证】+ 性能 A/B 同档【OW 900f：new
upd med 0.372/0.385/0.358 vs old 0.352/0.368/0.562 median 同档 + render/
swap 同档 + changesApplied 9/3/1 逐位 ×2 + 终档跨树 savenorm EXACT =
FOV 覆写缺省 -1 位级 + re-exec 面全冷结构零成本】；PITS 430 三坑【tile
精确 / demo pacing = 录制机 dt / re-exec 门面【banner 计数 + teardown 序
+ 活捕 ≠ 帧锁定】】；详见 `docs/archive/phase-3.48.0.md`）；
  门计数 237（**V3-20 用户实机诉求批：demo 中文标题 + 菜单全景背景 + 戏字 + 主机无限等待 v3.47.0** 门 237 全
PASS【11-12 用户实机 4 条反馈（v3.46.0 多人页首用）——**V3-20**（11-12 用户实机诉求入表，V3-18/19 先例）】：
**①demo 中文标题**【index.json 每条目 +title 可选【absent = 文件名回落】——10 条：挖矿打造工具/种植与进食/
受伤与回血/房子与床/建造皇宫/材料收集/引水成河/黑夜历险/下界传送门/末影龙讨伐；parseDemoIndex key 词表
+**字形安全 fail-fast**【title 每码点 = 可打印 ASCII 或 kCjkGlyphs 成员，否则命名拒收 U+XXXX——③的门盲点
反转为输入纪律：菜单显示名缺字 = init 点名不静默回退问号】；显示面 ×2 = 菜单 tier-2 行【title · mm:ss】+
--list-demos 列】；**②菜单全景背景**【黑屏用户报障——MC 全景形：`--panorama <out>` CLI seam【管理旗互斥
全部游戏旗】= config 种子 fresh 世界 + **40 帧 fixed-dt 1/60 update 预热**【地形网格在 update 流送集成
——render-only 预热 = 纯天空门内捕获 PITS 429②】+ 出生点瞭望 +18 块俯 0.30 rad + **首帧 discard
render**【Mesa 首交换黑帧】+ 8 向 640×360 拼接 **5120×360 闭环环带**【view7→view0 yaw 连续 = GL_REPEAT
无缝前提】；确定性 = ×2 字节恒等 + ≡ committed 资产 704 KB【seed 123456789，PITS 317 可再生】；
renderMenu 背景 = 延迟加载【仅菜单路径——demo/net/--new 零成本】+ **cover-fit UV**【(w/h)×(stripH/stripW)
裁宽满高等比——非等比拉伸 = 树木拉尖门内捕获 PITS 429③】+ **帧锁定慢速平移**【m_menuFrame % stripW 纯
函数 = S1 ×2 RAW 确定性；85 s 环】+ 0.55 冷暗 tint 面纱【文字对比度】；缺失/失败 = named warn + 旧纯色
clear 回落【菜单不因装饰失败】；render() +`withUi` 参数【缺省 true = 游戏面位级红线；全景 seam 用 false
= 无 HUD 世界 pass】+ takeScreenshot 重构 readFrontBuffer 提取【拼接复用】】；**③字体 +12**【戏植血房
宫皇城河黑传送讨——**戏 U+620F 实证缺失** = 「创建游？」根因【门 236 文档误记「全在 457 表」= 新菜单页
无截图断言的门盲点 PITS 429①：S1 锚 = 标题页/canary = solo demo/网络臂 = 日志，无一覆盖多人页像素】；
代码点序插入 + 后缀 +1..+12 重格 + atlas 2208→2272【71 行——region 551 满后增长】+ top-512 红线
131072 px 恒等 + FNV re-pin 5062bdace4d01da3 + test_font 全 re-pin 32/32 = **跨树文本边缘白名单一次性
门面**【canary 144-187 px 0.016-0.020% 逐 px 审计 100%，下版无字体变化即恢复 EXACT】】；**④主机无限
等待**【10s 硬超时用户报障——netHostHandshake 首客 = 无限等待：250ms accept 轮询【kNetWindowAttemptMs
孪生】+ **1s 重渲染节拍**【等待期窗口显示天空 + HUD——黑窗改善；首帧 discard 防 Mesa 黑帧】+ **10s 心跳
日志**【still waiting for the first client (N s — the door is open)】+ **ESC/关窗 = 命名取消**【输入
泵——等待可退出，进程不僵死】；附加客 3s 窗不变【N 定形 lockstep 前提】；kNetStallTimeoutSec 保留
【运行期屏障 stall 消费】；**模拟冻结** = 等待期无 update() → 世界静态 → fresh WELCOME 零字节权威不变
【首客仍 fresh 形，无 REJOIN 快照复杂度】】；3022/3022（+1 IndexTitleParse 6 面【absent 回落/round-
trip/非串/空/缺字形 U+9F98 点名/坏 UTF-8】+ banner re-pin 1）；**S1 重锚 base20 = v3.47.0 全景标题**
【f60 无输入 ×2 RAW 逐字节【pan 帧锁定纯函数实证】+ 旧锚 diff 100% 全背景【用户诉求的视觉变更论证】+
defined mouse (10,10) + 槽不创建 → 111279 B】+ **全景臂**【--panorama ×2 字节恒等 + ≡ committed】+
**标题臂**【--list-demos 中文列】+ **S6 字形安全**【篡改 index 于龘 → rc 1 命名拒收】+ **菜单页臂**
【多人页 ×2 RAW EXACT【**创建游戏/加入游戏全字形 = 戏修复实证**】+ 教学 tier-2 ×2 RAW EXACT【中文
标题】】+ **等待臂**【菜单主机 wgate + CLI 客机 **13 s 延迟连接**【旧 10 s 死区】×2：心跳 ≥1 行 +
客机 joined + net chat[wgate]: TokenMine.cpp【WELCOME hostName 回归】+ 双 rc 0 + **宿主档 ×2
savenorm EXACT @700f**【300f 首跑差 = 火簇燃尽边界翻面——live net 臂存档断言 ≥700f 火稳态帧纪律
PITS 429⑤/PITS 385 族】】+ canary 4×2 新≡旧（tm_v346 v3.46.0）【树内 RAW r1==r2 EXACT ×4 + savenorm
跨树 EXACT ×4 + 跨树 RAW = 字体增长文本边缘白名单【审计脚本 g233 复用】】+ 性能 A/B 同档【OW 900f：
new upd med 0.396/0.468/0.410 vs old 0.407/0.424/0.456 median 交错入带 + render/swap 同档 +
changesApplied 9/3/1 逐位 ×2 + **终档跨树 savenorm EXACT** = 菜单装饰零世界面结构零成本】；**门内捕获
PITS 429 五坑**【①新菜单页须截图断言 + 词表核证输出逐字回读【门盲点族首案】②全景两预热【update 流送
集成 + Mesa 首交换黑帧】③cover-fit 非 stretch + 环带闭环 ④--list-demos CJK 字节列宽 cosmetic ⑤net 臂
存档对跑火稳态帧 700f】；详见 `docs/archive/phase-3.47.0.md`）；
  门计数 236（**V3-17d 主菜单：多人页 + MOTD v3.46.0** 门 236 全
PASS【V3-17 相位 D/4 收官 = **3.x 矩阵收官项 23/23**；**零字体**：
创建/游戏/加入/服/务 缺口靠「创建游戏/加入游戏」措辞核证全在 457
表 = 跨树 RAW 恒 EXACT 门面延续】：**多人页**【名字字段 = m_menu-
Name 共享（登陆页同款态——文本输入生命周期扩至 {Login, Multi-
player, Join}，每页单字段 = 隐式焦点形）+「创建游戏」+「加入游
戏」+「返回」；**加入子页**【host:port 字段 + hint +「开始」/「返
回」+ 解析拒收行 "invalid host:port"（kSelected 橙）】；**menu-
ParseHostPort 纯函数**【host [A-Za-z0-9.-]{1..255} + 单冒号 + port
纯数字 1..65535——test 钉 7 合法 + 10 拒收面】；创建 = m_args.
newWorld + listenPort **kNetDefaultPort 5555 具名**【CLI --listen
<port> 显式面不变；既存档主机 = CLI-only（D16 fresh-only 先例延
续）】→ menuExit 3；加入 = host:port → connectHost/connectPort →
menuExit 4；**网络接线 = init 块原文提取**【netClientStart = --
connect 块（握手 + WELCOME 种子覆写）/ netPostScene = --listen 块
+ REJOIN 快照 + 客户端全玩家体 + MOTD 首聊行——CLI init 原位调用
位级不变，菜单 run() 3/4 共用（17c applyDemoArgs 范式）；host =
buildScene 后（HELLO 比对需世界种子）/ client = buildScene 前
（WELCOME 种子权威）】；**WELCOME +2 字段**【hostName str8 ≤12
（**空 = CLI 旧形**——客机回落 "host" 位级红线）+ motd str16 ≤
kNetMotdMax 64；**混版 = HELLO TM_VERSION 指纹先拒**（既有 face）
→ schema 增长兼容性免费】；**MOTD** = 主机 config `net.motd`
（getString 默认 "TokenMine.cpp"——**键缺省不写用户 config** P32
纪律；latinOnly + 64 cap）→ 客户端**世界建成后首聊行** display-
Chat(0, motd) + 日志点名【12c1 大厅 MOTD 意念最小形——服务器列表
ping 面不做记偏离；表现层不入哈希 12c1 D21 先例】；**名字消费**
= m_menuNetActive 门【菜单驱动才换名：CLI --connect 恒 "client" / --listen 恒 "host" = 位级红线；主机 WELCOME.hostName + 自身 m_playerNames[0] + 客机 HELLO name 三处】；**R7 菜单面守卫**【写档单收口（run 尾 writeSave 门）+ connectHost.empty()——菜单加入运行时设 connectHost 绕过 argv --connect×--save 拒收 = 客机退出写档可覆主机槽【同 slot 名形】，门内定案捕获修 PITS 428②】；menuStubLayout/menuStepStub/kMenuLaterFace + 2 单测死码清除（17d 实面取代，教学 stub 17c 同款先例）；3021/3021（+4：MenuMultiplayerTest Layout 5 面 hit/Step 6 面 + MenuJoinTest Layout/Step/ParseHostPort 10 面 + NetProto.WelcomeHostNameAndMotd round-trip + 空形 + cap 拒收 2 + 边界含界；Stub 2 删 = 净 +4；banner re-pin 1）；**S1 重锚 base20 = v3.46.0 标题**【f60 无输入 ×2 RAW 逐字节 + 旧锚 diff 单行版本行有界断言 + defined mouse (10,10) + 槽不创建】+ **登陆臂回归**【17c 面未动——单人 → gate → 开始 → 600-f ≡ --new savenorm EXACT】+ **网络臂三形×2**【**A 菜单主机 + CLI 客**【hgate 名 + 默认 MOTD：客机 `net chat[hgate]: TokenMine.cpp` 首聊行【WELCOME hostName 消费实证】+ 主机 `client 'client' joined`【CLI legacy 名】+ hash f300/f600 跨机逐字 + 主机 save savenorm ×2】/ **B CLI 主机 + 菜单客机**【cgate 名：主机 `client 'cgate' joined`【HELLO name 消费实证】+ 客机 `net chat[host]: TokenMine.cpp`【空 hostName 旧形回落】+ 主机 save savenorm ×2（客机不写 = R7 守卫生效）】/ **D 纯 CLI**【legacy "host"/"client" + 默认 MOTD 首聊行 + hash 逐字 + save savenorm ×2——CLI 位级形实证】；双窗臂方向定式 PITS 428①【WM 二窗互杀：受驱动窗 = 存活窗】】+ canary 4×2 新≡旧（tm_v345 v3.45.0）【**solo 路径 net 面全冷** = 结构免疫：树内 RAW r1==r2 EXACT ×4 + savenorm 跨树 EXACT ×4 + 跨树 RAW EXACT ×4【零字体 = v-UV 不变，PITS 425④ 不复发】】+ 性能 A/B 同档【OW 900f --new：new upd med 0.607/0.599/0.599 vs old 0.591/0.597/0.584 median 同档 + render/swap 同档 + changesApplied 9/3/1 vs 9/2/1【win2 = real-dt 域先例】+ 终档跨树 savenorm EXACT = 多人页/MOTD 零世界面结构零成本】；**门内捕获 PITS 428 四坑**【①WM 二窗互杀 + reparent BadWindow = findw 重试 + 臂方向定式 ②R7 菜单面漏网 = 写档收口守卫 ③60fps 机菜单臂 --frames 700 帧预算 ④xdotool 名搜索环境污染 = 锚定正则 + 异标题 config + search --pid 三路冗余】；详见 `docs/archive/phase-3.46.0.md`）；
  门计数 235（**V3-17c 主菜单：登陆页 + 教学两级 v3.45.0** 门 235 全
PASS【V3-17 相位 C/4——BACKLOG 规格③④；**零字体**：17c 词表全在
457 表【登/陆/请/符/暂/支/演/示 8 缺字靠措辞规避——「名字（可
选）」/「需联机」】= 跨树 RAW 恒 EXACT 门面延续】：**Login 页**【
标题→单人经此页——BACKLOG「登陆页（本地名字——singleplayer 可
选）」；名字标题 + 300×40 面板输入框 +「（可选）」hint + 开始/
返回；**文本输入生命周期** = m_textInputOn 页入开/页出关【SDL_
StartTextInput 仅登陆期开 = 创造搜索/聊天先例，结构性免疫根】+
Input frameText/frameBackspace【SDL 文本编辑面——17c 第 3 消费
方】+ **latinOnly 净化 + 12 cap**【net HELLO name 载体域 = 17d 消
费点】+ m_menuName 默认 "player"【可选面——直接开始 = 默认名；
空名回落】+ **会话态零 format**【名字不入存档——solo 显示面】】；
**教学两级**【tier 1 = kDemoCategories 5 章 +「· N 个」计数【init
缓存 m_demoIndex = loadDemoIndexChecked 结果成员化——既有
fail-fast 不动零额外 IO】/ tier 2 = 章内 demo「name · mm:ss」
【**.dmo 剥除 + scale 1.0**——长文件名防溢出门内截图冒烟捕获
PITS 427②；tier-1 章行 1.5 不变】+ coop 行「需联机」badge】+
**coop 拒收**【tier2 LaunchDemo 前 mode 检查：需联机消息 + 日志
点名 = net×demo 互斥 main.cpp:382 同款——solo boot 跑不了 coop
demo；index coop 章空 = 拒收面单测覆盖 + 门臂空章截图】；**菜单
驱动 demo = startDemoFromMenu**【main.cpp:628-669 --demo headless
parse 复刻：loadDemoFile **严格永不 force**【菜单 = 发行内容面，
init 交叉检已验证】+ world spec→args【fresh seed/newWorld / save
slot / scene】+ m_args.demo/demoFile + **applyDemoArgs = init
--demo 块原文提取共用单源**】→ run() menuExit 2 → buildScene →
runDemoReplay = **CLI --demo 位级孪生**】；mm:ss = main.cpp:
601-605 **逐字**【total/3600, (total%3600)/60 非 ceil——初稿
ceil 03:03 vs --list-demos 03:09 不符门内捕获 PITS 427③】；render
三新面【login/tutorial tier1/tier2】hover 从 uiMouse() 逐帧派生
【**m_menuHovered 成员移除** = 17c 重构：循环/渲染零共享帧态】；
3017/3017（+5：MenuLoginTest Layout/Step 4 面 + MenuTutorialTest
Layout/Step 7 面/LengthText index 真实值 3 钉 + TitleActions
re-pin item 0→Login；banner re-pin 1）；**S1 重锚 base20 =
v3.45.0 标题**【f60 无输入 ×2 RAW 逐字节 + 旧锚 diff 101 px 单行
rows 164-169 = 版本行有界断言 + defined mouse (10,10) + 槽不创建
→ 21910 B】+ **登陆臂**【单人 → 6×BackSpace 清默认【PITS 427④：
初臂 4 = 剩 "pl" 假异常——"player" 6 字符计数】→ type "gate" →
开始 → 600-f：日志 `singleplayer's name 'gate'` = frameText +
frameBackspace **双通路权威** + **存档 ≡ 直接 --new savenorm
EXACT**【名字会话态不入档 = 位级孪生延续】】+ **教学臂**【教学 →
day1 → guide_mining：`Loaded demo scene pilot_mine` + `Demo
replay` 日志面 + 菜单 ×2 savenorm + RAW EXACT + **菜单 ≡ CLI
--demo guide_mining savenorm EXACT = applyDemoArgs 共享单源零
分叉最强形**】+ **coop 空章臂**【多人协作 0 demo = 标题 + 返回
零行零崩溃截图】+ canary 4×2 新≡旧（tm_v344 v3.44.0）【树内 RAW
+ savenorm + **跨树 RAW EXACT ×4**【零字体 = v-UV 不变，PITS 425④
不复发】】+ 性能 A/B 同档【OW 900f：new upd med 0.722/0.661/0.697
vs old 0.740/0.778/0.754 median 交错入带【old 轮 render max
14957ms 一次性 OS 停顿】+ render/swap 同档 + changesApplied
9/3/1 vs 9/2/1【win2 = streaming 边界 real-dt 域门 207/210/217
先例】+ **终档跨树 savenorm EXACT** = 零世界面结构零成本】；
**门内捕获 PITS 427 四坑**【①背景构建竞态 + 旧路径日志假完成
信号 = g139 中途改源混 .o 链接失败 + timeout 孤儿 ninja 先例
【改源前 pgrep -x ninja 必须为空】②tier-2 长文件名 @1.5 出行
hover 条【.dmo 剥除 + 1.0 修】③mm:ss ceil vs 逐字公式 ④清默认
名计数 6 非 4 = "plgate" 假异常】；详见
`docs/archive/phase-3.45.0.md`）；
  门计数 234（**V3-17b 主菜单：设置页 v3.44.0** 门 234 全 PASS【V3-17
  相位 B/4——BACKLOG 规格 = config 表单化编辑 view_distance/
  day_length/天气/声音/ui.scale/窗口 + 严格读 + 写回 config.json】：
  **8 行表单**【视图距离 4..64 ±4 / 白天长度 60..86400s ±60 / 天气
  toggle / 声音 0..10/10 ±1 / 界面缩放 1.0..4.0x ±0.5 / 全屏 toggle /
  窗口宽高 ±64】+ 保存钮 + 「部分项重启后生效」hint——**零文本输入**
  【数值全 stepper/toggle，SDL 文本输入面不碰】+ ESC 返回 / Enter 保存
  便利；纯布局 + 状态机 = menu_layout.hpp test 孪生（gate xdotool 点击
  同源公式——控件 id = row*2 minus/toggle、row*2+1 plus【toggle 行
  dead】、保存 32）；**ui.scale = 唯一运行时生效面**【m_uiScale 每帧
  uiSize() 读——点击 + 后菜单布局实时 reflow = 活体证明；世界启动
  buildScene 重读 config 同值；其余行 = 世界启动/下次启动生效——
  streamRadius/帧锁定步长/Window::init only 记录】；**写回 = 既存未用
  的 Config::save**（config.cpp:57——保存钮 confirm 后整档 dump：
  Json::Object = std::map → 键序字母归一 + 2-space 缩进 = 记录偏离，
  **值全保**【未动键原样存活——gate 断言 view_distance 80 / day_length
  600 / seed / window 尺寸 / player 节全在】；整值出整数 80 非 80.0 +
  非整最短往返 0.7 非 0.700000 = Json::dump 现形）；**字体 +3 屏宽项**
  【设置页词表核证缺口——全屏/窗口宽/部分项重启后生效】= 代码点序插入
  + 后缀 +1..+3 重格，**atlas 2208 不增长**【69 行 headroom 承接：
  max cell 551 = row 68——457 表】= 归一化 v-UV 不变 → **门 233 跨树
  文本边缘白名单不复发（PITS 425④ 一次性门面验证）**；FNV re-pin
  6b4fde4b271b467e + test_font 全 re-pin；3012/3012（+2 MenuSettings
  Test：Layout 8 面 hit【含 toggle plus dead】/ StepActions 11 面；
  banner re-pin 1）；**S1 base20 重锚**【f60 无输入 = 标题 ×2 RAW 逐字
  节 + 与旧锚 diff = 95 px 单行 rows 164-168 = 版本行 v3.43.0→v3.44.0
  有界断言 → base20 = v3.44.0 标题 21917 B；**PITS 426②：菜单标题含
  版本串 = 菜单期 S1 逐版重锚**（≠ 游戏期结构免疫免重锚——标题是像
  素活面）】+ **设置臂**【xdotool 设置 → 天气 开→关 → 界面缩放 1.5→
  2.0【LIVE reflow——点击序 = 布局稳定形：reflow 控件在 @1.5 几何点击
  中最后】→ 保存 @2.0 几何 (340,640)：`settings saved to` + 写回断言
  PASS + **a3 臂**【修改后 config 标题 ×2 RAW EXACT @ scale 2.0】】+
  canary 4×2 新≡旧（tm_v343 v3.43.0）【设置页只在点击后画 = 结构免
  疫：树内 RAW r1==r2 EXACT ×4 + savenorm 跨树 EXACT ×4 + **跨树 RAW
  EXACT ×4**（同字体 = v-UV 不变）】+ 性能 A/B 同档【OW 900f：new upd
  med 0.589/0.558/0.604 vs old 0.552/0.606/0.602 median 交错入带 +
  render/swap 同档 + changesApplied 9/3/1 逐位 + **终档跨树 savenorm
  EXACT** = 设置页零世界面结构零成本】；**门内捕获 PITS 426 两坑**
  【①value 列中心 = 标签右缘与按钮左缘中点【初版 (w-150)/2 与标签叠
  字——截图冒烟捕获】②标题版本串 = S1 逐版重锚】；详见
  `docs/archive/phase-3.44.0.md`）；
  门计数 233（**V3-17a 主菜单系统：标题页 + 教学入口 + 字体 +21 v3.43.0**
  门 233 全 PASS【11-07 用户实机诉求首相位；V3-17 拆 4 相位 17a-d，本相 =
  菜单架构 + 标题页 + 3 stub，**表现层零模拟**】：**第 4 循环** =
  runMenuLoop（window+renderer+buildUiAssets 后、buildScene 前——
  menuEnabled 五形绕开【demo/net/script/--new/管理旗 = 结构免疫根】）+
  renderMenu【clear kMenuClear 0.04/0.05/0.08 + UiBatch only——禁
  render/renderUi 世界未建；调色板/原语 = renderUi 文件局部 lambda 的
  拷贝，renderUi 原文零触碰 = 游戏面位级根】；**标题页** = logo
  「TokenMine.cpp」scale 2.0 + 版本行 + 5 项单人/多人/设置/教学/退出
  【hover 白条 + click/Enter 激活 + ESC 返回/退出；零新 GameKey】；
  **单人 = 直接 fresh world-start**【--new 形：config 种子、存档不触
  碰、m_args.newWorld = true + buildScene——m_frameCount 自世界首帧 0
  起 = 直接 --new 位级孪生】；多人/设置 = stub「the later face」
  （17b/17d）；**教学 stub = kDemoCategories 5 章标题渲染**（两级
  demo 列表 + mode 过滤 + 需联机 badge = 17c）；**buildUiAssets =
  buildScene 头提取幂等**【ui shader + font 纹理 + m_uiScale/m_fontScale
  ——菜单 init 建一次，单人启动 buildScene 重入跳过 = GL 资源单加载】
  + run() 分支【菜单退出 = save 写跳过 + 无 loop；单人 = buildScene +
  runGameplayLoop】；**字体 +21**【人设教学返主距气声缩窗联创继第大
  维远征历协——菜单五页 + 5 章标题全字核证】= 代码点序插入 + 后缀
  +1..+21 重格【侦察「尾部追加」否决：glyphUv = lower_bound 有序表——
  v3.15.0 于 / v3.14b 九重格机制先例】+ atlas 2112→2208【region
  V3-10d 起 528/528 满——font.hpp 预定「next addition must grow」形】
  + **top-512 红线 131072 px 逐字节恒等**【生成器自检 + 区哈希
  74b5d1418347dab6 不变】+ font.png FNV re-pin 9d0c9e32976679ff +
  test_font 全 re-pin 32/32【锚 10 + 向量 56 + 新增 3 成员钉 主147/
  学256/远498 + 尺寸 2208】；assetFNV 变 = 混版 net 互拒（预期记档）；
  **S1 重锚 base20**【f60 无输入 = 标题菜单 21900 B @ 679×744 锚几何
  ——论证 = 菜单无输入渲染纯函数【17a 全静态无墙钟入像素，fps_cap 只
  pacing】×2 RAW 逐字节恒等 + **defined mouse face**（S1 两跑各
  xdotool warp (10,10) 全按钮外 no-hover——hover 是首个鼠标位置入像素
  的无输入锚面 PITS 425②）+ **槽不创建断言 PASS**【菜单退出 = 世界
  未建 = --save 槽不触碰——新 S1 面】】；**click 臂**【xdotool 单人
  中心（UI (227,214) = 窗口 (340,321)，layout 纯函数同源 test 钉）→
  600-f 无输入退出存档 vs 直接 --new 600-f → **savenorm EXACT** =
  菜单零模拟贡献最强形】；3010/3010（+5 菜单族：TitleGeometryAtGate
  Space / StubGeometry / TitleActions 11 面 / StubBack 4 面 / TitleLabe
  lsAndChapters 词表 + 5 章单源；banner re-pin 1）；canary 4×2 新≡旧
  二进制（tm_v342 v3.42.0）【demo 绕菜单 = 结构免疫实证：树内 RAW
  r1==r2 EXACT ×4 + savenorm 跨树 EXACT ×4 = 零世界差；跨树 RAW =
  **字体 v-UV 重缩放文本边缘白名单**【92-118 px = 0.010-0.013%——
  atlas 长度变 = 全部字形归一化 v（y/高度）重缩放 → 线性过滤亚 texel
  偏移 → 文本抗锯齿边缘差【finished 面板/toast/clock/badge】；逐 px
  审计 100% 文本边缘【邻域 text-like 灰白】+ 零世界像素 + 心行/图标 0
  差 + diffmap 留证；17b 起两树同 2208 字体 = 恢复 EXACT】】；性能 A/B
  同档【旧 = tm_v342 v3.42.0 + g139 双树两轮：round1 new upd med
  0.361/0.513/0.573 vs old 0.389/0.396/0.349（new 轮内升 = 机载漂移
  loadavg 2.1）+ control 轮 0.579/0.611/0.586 vs 0.427/0.614/0.605
  （median 交错入带）+ render/swap 同档 + **changesApplied 9/3/1 逐位
  ×2** + **终档跨树 savenorm EXACT**（control 轮）= 结构零成本——菜单
  = 第 4 循环 world pass 位级不变】；**门内捕获 PITS 425 四坑**【①
  beginFrame viewport = DRAWABLE【renderMenu 初版用 UI 空间 453×496 =
  glViewport 压缩左上角——render() 双尺寸分工】②hover 鼠标位置依赖面
  = S1 锚须 mouse-warp 纪律 ③字体尾部追加否决 = lower_bound 有序不变
  量 + 侦察 cell 号混淆 ④atlas 长度变 = v-UV 重缩放跨二进制文本边缘
  差】；详见 `docs/archive/phase-3.43.0.md`）；
  门计数 232（**V3-18 存档扩展名 v3.42.0** 门 232 全 PASS【11-08 用户
  诉求「.json 扩展名体现不出压缩后的 json，与没压缩的混淆」；**零
  format**【容器 = V3-7 确定性 gzip 不变】/ **零像素**【纯 IO】/ 零
  config】：**路径族单源** = slotWritePath/slotReadPath（save_slot.hpp
  公开）——新写形 `<slot>.json.gz` + 读**两级探测**（.json.gz 先、
  legacy .json 后 = **零迁移**——legacy 槽可读，下次写自动换名温和
  迁移，V3-7 魔数探测同款先例）；Game::saveWritePath/saveReadPath
  委托（writeSave/autosave/exit 共享写恒新形，tryLoadSave + demo
  save-spec 检查走探测）；**SAVE-3 管理面双扩展名**【listSaveSlots
  两形枚举 std::set 去重（.json.gz 赢摘要）/ readSaveSlotSummary
  探测读（缺失 = "no such save slot" 探测先行点名）/ copySaveSlot
  探测读 + **新形写**【复制即 legacy 槽名迁移】/ renameSaveSlot +
  deleteSaveSlot **消费全槽**【双形皆存在删孪生】】；**demo scene
  资产随改**【assets/demos/scenes/ 11 个 committed 资产 git mv →
  .json.gz + mk_scene.py 输出新形 + demoScenePath = 新形 +
  demoSceneReadPath(name, dir = "assets/demos/scenes") 两级探测
  参数化【dir 面 = 测试 scratch】+ init 交叉检（loadDemoIndexChecked）
  走探测】；文案 --help --save 行 + CONTENT_GUIDE_CONFIG /
  ARCHITECTURE（目录树 + 存档节）/ README 存档槽行；gate_compare.py
  已魔数探测零改动；3005/3005（+6：SaveSlotTest 5【写形/两级探测/
  双形枚举去重/复制重命名迁移含全槽消费/删除全槽】+ V316aDemo
  ScenePathTwoStageFind + 2 既有断言 re-pin【缺失槽点名 = 探测先行 /
  demoScenePath 后缀】）；结构免疫第 113 次【S1 ≡ base19 逐字节 ×2 +
  savenorm EXACT——纯 IO 零像素；**门内捕获 PITS 424④**：WM 平铺漂移
  679×744→1280×720 = S1 几何破锚【IHDR 宽字段 DIFF 内容全同】= S1 门
  config 直接请求锚几何 679×744（config_s1.json 换版，不再赌 WM
  心情）S1 ≡ base19 恢复】+ canary 4×2 新≡旧二进制（tm_v341
  v3.41.0）RAW+savenorm EXACT + **迁移臂**【新写 .json.gz 5336 B
  payload → 764 B on disk / legacy .json 名可读 / 干净退出写回双形
  并存 list 去重 / copy 新形 / delete 全槽 / --list-saves 双扩展名】+
  **scene 臂**【guide_mining 11387f 自 pilot_mine.json.gz 回放 +
  --list-demos 交叉检 OK 10 scene 全 .json.gz】+ 性能 A/B 同档【clean
  轮 win1/2 ±0.003 恒等 + win3 new ≤ old + changesApplied 9/3/1 逐位
  + 终档跨树 savenorm EXACT = 纯 IO 结构性零成本】；**门内捕获 PITS
  424 四坑**【①路径族 = 参数化探测单源【scene 交叉检初版硬编码
  .json 后缀 = 11 资产重命名后全索引假拒 + 测试 scratch 面恒假拒两
  测试红】②双形槽消费语义【copy 新形写 / rename+delete 全槽删孪生
  = 否则残留旧形污染 list】③list 去重 .json.gz 赢 ④WM 平铺漂移 = S1
  几何破锚】；详见 `docs/archive/phase-3.42.0.md`）；
  门计数 231（**V3-19 死亡屏计时 v3.41.0** 门 231 全 PASS【11-08 用户报
  障「死亡界面存活时间不停增加」；**表现层 3 点修**——零 format / 零
  config / 零新资产】：根因 = 死亡屏「存活」行活读 m_frameCount
  （game_ui.cpp:2042）——死亡后世界模拟照跑帧继续推进数字一直涨，其余
  四行（采挖/放置/击杀 = 会话计数器、行走 = 物理冻结）天然静止唯此行
  脱缰；修 = ① PlayerSession + `int deathFrame = -1`【会话态不存档
  = 死亡屏会话面 V3-13 同款偏离】② alive→dead 转移块（SURV-7
  deathCount++ 旁）`s.deathFrame = m_frameCount` ③ 死亡屏读改快照
  `Player::survivalStatsLine(deathFrame, frameCount)`【**纯函数** =
  deathCauseLine 的孪生——cause 行读死亡的 DAMAGE INFO，此行读死亡的
  FRAME；**-1 回落 = 旧活读位级红线**】；**死亡屏两帧臂（新断言，
  BACKLOG 规格）**：8×8 平台 + 玩家 y84 悬空（fall 30 → dmg 27 > 20
  无输入无 mob 确定性坠死 @ f≈97，base 30-f 场景）+ day_length 1e7
  冻日——**新树** --frames 254 vs 434 存活行 crop（y468-498 实测
  bbox）**AE=0 逐像素冻结**（两帧同文「存活 0 分 1 秒」）vs **旧树
  对照（TDD 前置复现）** tm_v340 同臂 **AE 43/42 px**（活读爬升
  「4 秒→7 秒→10 秒」秒位字形差 = 修复前行为实证——既有 ×2 RAW 同
  帧协议抓不到跨帧漂移，本臂专治）；2999/2999（+1
  SurvivalLineIsDeathFrameSnapshot：快照帧独立 + 回落活读 + 整式边界
  3600f = 1 分 0 秒）；结构免疫第 112 次【S1 ≡ base19 逐字节 ×2 +
  savenorm EXACT——死亡屏只在死时画锚场景无死亡零像素】+ canary 4×2
  新≡旧二进制（tm_v340 v3.40.0）RAW+savenorm EXACT【无死亡 = 存活行
  冷路径】+ 性能 A/B 同档【表现层零自成本】；**门内捕获 PITS 423 两
  坑**【①死亡屏行 y 名义位（h/2+74）≠ 渲染 bbox（实际 top ≈ h/2+108
  = 标题 scale-2.0 的 32-px 行步下推——按名义位 crop 裁到「行走」恒
  0 行 = 假 EXACT 新旧全同文修复不可见；crop 带先截图目测定 bbox
  再裁，PITS 384⑤ 续篇）②两帧臂 = 日冻结配置 day_length 1e7（太阳
  <0.001° 位移 = 0.55 黑罩后背景 0-diff，crop 可严格 EXACT）】；详见
  `docs/archive/phase-3.41.0.md`）；
  门计数 230（**V3-16h② 扩展指导 demo 族 ②打末影龙 v3.40.0** 门 230 全
  PASS【V3-16 相位 H/7 收官支 = **10 主题全完成**，16h 拆两版①下界门
  /②末影龙；**零内核**——末地嵌眼/travelEnd/龙 boss/水晶/珍珠/爆炸/
  netherite 甲全既有 V3-10a-d + V3-10b + SURV-1 基建，16a 的
  scene/panel_click/索引全复用】：**guide_dragon 15214f 04:13**【scene
  = 12×12 平台 x0..11 z0..11 顶 y54 正午 SURVIVAL **mobs ON** + 预置
  ender_eye 12 (h0) + ender_pearl 1 (h1) + **netherite 甲 4 (h2-h5)**
  【RMB 即穿 SURV-1 held-piece 链无面板，20 AP = 80% 减伤 enderman
  6→1.2/击 16-hit budget】+ **end_portal_frame 5×5 环 12 格** center
  (6,6) 未嵌眼【frame survival 不可得 destroyable-false 无 recipe = 预
  置，nether obsidian 帧同款；4 角 = 缺口入 center 通道】；tour = P0
  → **装备 4** → **嵌 12 眼**【select h0 先【gd9 捕获：s2a 后 selection
  = h5 忘切 = 0 嵌眼】+ 入 center + 11 格任意序 + **GOOD cell (6,4) 末
  位**【PITS 421】→ 同帧 "End portal activated at (6, 54, 6)"】→ 站入
  60-f 传送【"Traveled to end at (40, 53, 0)" 1:1 落 entry platform
  (40.5,53,0.5) 朝西；**dragon --dragon-damage 200 同帧杀 f1442** +
  egg (0,54,0) + 23 orb 200XP + 240-f ascension 仪式】→ **珍珠 28°
  弧西掷 40-m**【flat 仅 12-m【gd7】，28° = v²sin2θ/g + 高度 = 40-m
  全程一掷【gd13】；z-0.6 aim 绕行【gd10 捕获：z0.5 弧穿 (2,54,0) 晶
  盒 = shatter_on_arrow 全 projectile 扫掠吞珍珠】；throw timing 相对
  流送钉【gd17 捕获：早 40-f = 穿未载 origin chunk 244-f 虚空飞
  PITS 408⑤】→ "pearl teleport to (1.89, 54.69, -4.30)" 2.5-m offset
  落 frame 顶 + 跌落复锚 y53】→ **入 center**【step-up frame (1,53,-2)
  + step-down 入 3×3 中心【出口门环 = 1-block 实心墙 PITS 422⑧】→
  (0.61,53,1.37) honest-landing pin【gd15 捕获：step 漂移 0.49-m】】→
  **破 2 出口水晶**【(2,54,0) f1960 + (-2,54,0) f2019 bare-hand
  hardness-0 瞬破 explode r3 爆坑 28 格 endstone + frame destroyable-
  false 存活；**egg 完好**【gd14 捕获：center 站位眼位入 egg box =
  LMB ray t0 挖蛋 hardness-0 瞬破 + 3600-f 重生——站位 (1,1) 眼位离
  egg box ≥1-m 解】；tower 晶 (±50,59,±50) off-route CUT 偏离记档】
  → 观蛋 + 11/23 orb 磁吸【xp 92；**12 早落 orb 穿未载 chunk 沉基岩
  洋 y5 持久 end_xp_entities** = streaming 时序产物记档偏离】→ 站
  center 等 900-f 共享冷却 → **返程 exit portal**【"Traveled to
  overworld (end exit) at (0, 54, 0) from (0, 53, 1)" 落 spawnPoint
  (0.5,54,0.5) 平台 NW 角】→ 观点亮门【lit 9/9 + eyed 12/12】收束；
  终态钉 overworld (0.5,54,0.5) **hp20**【0-5 击 1.2/击 甲内 + 主世界
  自然回血满】/ xp 92 / hunger 8 / **netherite 甲 4 件各 6.5 损** /
  inv 空【12 眼 + 1 珍珠消耗】/ end 段 egg 完好 + 水晶 0 + 32 air 编
  辑【爆坑 28 + enderman carry 4】+ 12 orb y5 / time 0.6726；**--
  dragon-damage 200 = 必带 CLI seam**【龙战不可手编 = 耦合移动目标，
  10d1 同款；无 flag 回放龙不杀 = demo 不完整记档】】+ **门内捕获
  PITS 422 八坑**【①传送后视图 re-anchor = yaw + 位置【pitch 已同步勿
  覆写——gd5 yaw stale 珍珠飞东南死 + gd6 pitch 覆写 -18° 珍珠 4-m】
  ②珍珠射程仰角主导【flat 12-m / 28° 40-m】③珍珠穿晶 = shatter 吞
  【gd10】④egg box = LMB ray t0 陷阱【gd14】⑤chunk 载竞 = 珍珠穿未载
  + orb 沉基岩洋【gd17】⑥step 漂移 0.5-m【gd15】⑦rim 大 yaw 多 look
  模型漂 = 破晶全 miss + journal 无晶编辑假 "crystals 0"【gd16/18】
  ⑧出口门环 = 1-block 实心墙】；2998/2998【banner re-pin 1，内容相
  位零新增】+ S1 第 111 次【f60 ×2 ≡ base19 逐字节 + savenorm EXACT】
  + canary 4×2 新≡旧二进制（tm_v339 v3.39.0）RAW+savenorm EXACT +
  guide_dragon ×2 RAW+savenorm EXACT【15214f mobs-on + --dragon-
  damage 臂全帧确定性】+ 性能 A/B 同档【OW 900f 三窗 upd med
  0.523/0.576/0.565 vs 0.527/0.583/0.557 + swap 15.25-15.38 同档 +
  终档跨树 savenorm EXACT = 结构性零成本】；详见
  `docs/archive/phase-3.40.0.md`）；
  门计数 229（**V3-16h① 扩展指导 demo 族 ①下界门 v3.39.0** 门 229 全
  PASS【V3-16 相位 H/7 = dimension 章节首支，16h 拆两版①下界门/②末影
  龙；**零内核**——下界传送门/8:1 映射/下界 worldgen/flint_and_steel
  点火全既有 V3-1 Phase B 基建，16a 的 scene/panel_click/索引全复用】：
  **guide_nether 10865f 03:01**【scene = 12×11 平台 x0..11 z-8..3 顶
  y54 正午 SURVIVAL + 预置 flint_and_steel h0 + **obsidian 4×5 传送门
  框**【14 ring 格平面 z=-4，x∈[4,7] y∈[54,58] 含角未点燃——obsidian
  挖掘 15-s/格 = 帧预置 prepared-start】；tour = P0 开场 → **点火**
  【flint_and_steel aim **底行顶面** (5.5,55,-3.5) 朝内面 → 命中面法向
  邻格 (5,55,-4) = interior → 同帧 "Portal activated at (5,54,-4)
  (4x5)"】→ **站入 + 传送**【walk 入 portal z-3.5，60-f AABB 重叠
  倒计时 "Portal entry: travel countdown armed" → "Traveled to nether
  at (1,55,-1) from (5,55,-4)" 8:1 映射落生成帧底中心 (1,55,-0.5)】→
  **下 frame** 到 nether 地面 y53【walk +z 4-m，2-m 落无坠伤】→ **观
  下界**【walk 回路 E/S/W/N + C 第三人称 sweep ×3：玄武岩柱 + 熔岩海 +
  无天穹红天 + 生成 portal】→ 收束（player 下界 (0.97,53,2.87) hp20
  flint_and_steel dur 63）；**返程不做**【下界生成 portal 返程 = 900-f
  共享冷却 + 2-m 上台帧难 + auto-re-travel 乒乓，② 走 end exit portal
  更自然，本支聚焦"去下界"】】+ **门内捕获 PITS 420 四坑**【①点火 aim
  底行顶面朝内面【外侧面 = 机制正确无反应，PITS 386① 同款】②传送 = 瞬
  移 author track 失效须手动 re-anchor【直设 g.x/y/z 到落点，无公开
  set_pos】③返程 auto-re-travel 乒乓【落点在 portal 内 → 900-f 冷却后
  auto 返程 → 再 auto 去下界，实测三振】= 下 frame 到地面规避 ④下界
  frame 悬空 2-m【生成帧 y54-58 底行 obsidian y54 顶 y55，nether 面
  y53，落点 y55 站底行非浮空】】；2998/2998【banner re-pin 1，内容相
  位零新增】+ S1 第 110 次【f60 ×2 ≡ base19 逐字节 + savenorm EXACT——
  banner = F3 文本面零像素】+ canary 4×2 新≡旧二进制（tm_v338 v3.38.0）
  RAW+savenorm EXACT + guide_nether ×2 RAW+savenorm EXACT + 性能 A/B 同
  档【OW 900f 三窗 upd/render/swap 同档 + changesApplied 逐位 + 终档跨
  树 savenorm EXACT = 零内核结构性零成本】；详见
  `docs/archive/phase-3.39.0.md`）；
  门计数 228（**V3-16g 扩展指导 demo 族 ⑩完整黑夜历险 v3.38.0** 门
  228 全 PASS【V3-16 相位 G/7 = survival 章节首支；**零内核**——弓/
  箭/火把/knockback/mob 生成/磁吸/自然回血全既有，16a 的
  scene/panel_click/索引全复用，纯内容 + 工具链增量】：**guide_night
  18301f 05:05**【scene = 40×26 平台 x0..39 z-25..-1 顶 y54 **time
  0.55 入夜** SURVIVAL **seed 7**【seedhunt 8 粒：首批 4 = sheep/
  chicken/chicken/**zombie f150 (20.5,-17.5) 唯一 hostile**，无
  skeleton【wither 箭站桩 9s 死】/无 spider【1.0-b/s 打不过 11.5-m
  列 kite 账本】】+ 预置 planks 9/coal 1/flint 2/feather 2；tour = P0
  开场 → kite NE 造 table → SE 停扎最小 combat kit【table
  (38,54,-2) + sticks + bow（P=g5 非 g4）+ arrows×1】→ **弓箭
  combat**【N 走到 (38.5,-14) 7-m，4 箭 full-draw 站射击杀 zombie
  **f3524**】→ 回 SE 造余 kit【select 非弓再开容器】→ **火把环 ×4**
  【(26,-13)/(19,-13)/(13,-13)/(19,-19)，先走到点再放】→ 黑夜巡视
  【C 第三人称 + E 面板展示——f3540 新 spawn = cow 被动，玩家 hp20
  存活至 dawn t0.058】→ 黎明 face E；终态钉 hp20 + stick 2/
  bow(dur380)/arrow 4 + 4 火把 + table + entities 0【掉落 120s 消散】】+
  **combat 力学 = 16g 核心创新**【**弓 = 短程 v²/g 11.25-m**
  【shoot_speed 15 + g 20，14-19-m 任何 ≤12-m lead 不中，v14 19-m
  4 箭全 miss 实证】+ 箭 **release 发射非 press**【aim→release 121-f
  追击推进 1.6-m，按 release 帧位置 aim】+ **hold=100 保满力**
  【hold96 1-frame 欠拉 = 99-power 19.79-dmg 0.2-hp 存活，v19
  实证】+ 弹道 lead mid-window【7-m +1.85/5.6-m +1.0/4.3-m +0.65/
  2.5-m +0.25】+ **knockback 定点 5 轮迭代**【arrowKnockback 4-b/s +
  2.5-lift，zombie 轨迹依赖哪几箭中，v15→v19 2→2→3→3→4 命中收敛，
  arrow_sim.py/aim_from_log.py 探针族】】+ **工具链增量**【gen_guide_
  night.py 场景 + build_guide_night.py beat 脚本 + arrow_sim.py/
  aim_from_log.py 弓箭弹道 aim pin 探针 + 8 段前缀验证】；2998/
  2998【banner re-pin 1，内容相位零新增】+ S1 第 109 次【f60 ×2 ≡
  base19 + banner 零像素】+ canary 4×2 新≡旧二进制（tm_v337
  v3.37.0）RAW+savenorm EXACT + guide_night ×2 RAW(169498 B)/savenorm
  EXACT + 性能 A/B 同档【OW 900f 三窗 upd med 0.575/0.582/0.586 vs
  0.562/0.583/0.579 + render/swap 同档 + changesApplied 9/3/1 vs
  9/2/1【f600 3v2 = real-dt streaming 抖动带，门 207 先例】+ 终档跨
  树 savenorm EXACT = 结构性零成本】；**门内捕获 PITS 419 八坑**
  【①弓短程 11.25-m 19-m 全 miss ②release 发射 ③hold96 欠拉 0.2-hp
  存活 ④knockback 定点迭代 ⑤持弓 RMB = 拉弓非开容器 ⑥火把先走到点
  再放 ⑦zombie 自 spawn 即追 s2 受 6 伤 ⑧inv_grid = 制作网格非背包
  + panel tap ≥25-f + bow P = g5】；详见
  `docs/archive/phase-3.38.0.md`）；
  门计数 227（**V3-16f 扩展指导 demo 族 ⑨河流 v3.37.0** 门 227 全
PASS【V3-16 相位 F/7 = build 章节第三支；**零内核**——16a 的
scene/panel_click/索引全复用，纯内容 + 工具链增量，内核零变更】：
**guide_river 19841f 05:30**【scene = 24×15 平台 x0..23 z-15..-1 顶
y54 正午 + stone 垫 y50-52 + **dirt 表层 y53**【裸手 0.75-s 挖掘面】
+ **1-deep 密封源水池** x18..21 z-13..-10 16 源【2-deep 弃用：顶层
源 resting-on-fluid 无水平传播 = 舀痕永久空洞——1-deep 痕 = 邻源
1 tick 补 level-7 稳，probe B 实证】+ campfire (10,53,-7) LIT +
SURVIVAL 预置 bucket h0 + torch h1；tour = 池巡视 → **挖河 15**【x2
顶面自 bank + x3..x9 沟内侧面带 + x10 过营火 + **x11 顶面挖**【门
内捕获：campfire 格内侧面挖邻格 = 射线首 non-air 必中 cross 块】+
x12..x17；磁吸随进随收】→ **舀水 1**【池远角源 (19,53,-13)——
level-7 痕不可舀（isSource = level==8 严格），第二舀必换格】→
**倒水 W** (2,53,-7)【站位 y54 穿越点落格盘算 PITS 418⑭ + re-anchor
pin (1.58,-7.0)】→ 观西梯度【8..1 铺 8 格，营火邻格 x9 湿 = T0+21
tick，**灭 = T0+22 帧**】→ 舀水 2 (20,53,-13) → 倒水 E (17,53,-7)
→ 观东梯度【2..8】→ **火把置沟北岸 (14,54,-5)**【水火对比：营火灭
vs 火把亮——MC 偏离记档；站位 (14.5,-3.5) AABB 零重叠盘算】→
**游泳横渡**【step-in 15-f + 14-m 252-f + space 25-f 升 + step-out
30-f——probe v3 pin，实测落点 (0.65,54,-6.16)，游后诚实 re-anchor
（v3.21 纪律）】→ E 面板展示 15 泥土 → C 第三人称双线巡视【终点
21.5 = 东缘 2.3-m margin——门内捕获 22.5 开放路径漂移冲过平台缘
y38 hp13】→ 收束；终态钉 对称 V 沟形【(x2..x17,y53) = 8,7,6,5,
4,3,2,1,campfire_extinguished,2,3,4,5,6,7,8】+ 池 14 源 2 痕 +
dirt 15 + bucket 空 + 零实体 + 终姿 (1.36,54,-4.76) hp 20】+
**工具链增量**【mk_scene fluids/campfires 两 strict 面【幂等 10232
B】+ 分段前缀验证 14 段【≤30 用户定案】+ **行走路线 = 列/行 2-m
分块 + 末腿同轴纪律**【PITS 418⑬ 两实例：mid-coast 1-m 横向 jog =
漂移放大器——s7 倒水三轮 + 游泳入口 4-m 东腿 coast 的 at(20) settle
不足 = 入口 x +1.77-m 东冲 → 252-f 泳 pin 短停河心 x6.25 → 后续
20-m 巡视东腿冲过平台缘；修 = 入口列 x18.5 走 z 末腿同轴（coast 仅
z 向，x 列锁定）】】；**门内捕获 PITS 418 十六坑**【journal 重复块
响亮拒 / 2-deep 顶层源不传播 / 第二舀必换源格 / 沟端列长穿线挖后
卡死 / fire remaining real-dt / --demo-author 输出形 / scene 名
committed 目录 / timeline 键词表小写 / zsh $GC 空 / 游泳腿显式
hold + 相对坐标 + pos 断言带 y + 平台域 / walk_leg 显式 hold = 帧非
米 / campfire 侧面邻格挖 / mid-coast jog 漂移放大器 / y54 穿越点落
格 / 池格非实心 = 选列验整列身下实心【x18.5 列穿池落水停池心】/
**finished = 模拟冻结 dwell ≥240-f**【s8 段 F+100 存档 cascade 仅
1 tick 实证】】；2998/2998【内容相位零新增 + banner re-pin 1】+
**S1 第 108 次**【f60 ×2 ≡ base19 + banner 零像素复验】+ canary
4×2 新≡旧二进制（tm_v336 v3.36.0）RAW+savenorm EXACT + guide_river
×2 RAW/savenorm EXACT【gmA≡gmB 433812 B】+ **性能 A/B 同档**【OW
900-f 无输入三窗 upd med 0.555/0.609/0.583 vs 0.599/0.626/0.625 +
render 0.563/0.708/0.642 vs 0.620/0.706/0.683 + swap 15.32/15.23/
15.27 vs 15.23/15.18/15.18 + changesApplied 9/3/1 逐位 + 终档跨树
savenorm EXACT = 结构性零成本】；详见
`docs/archive/phase-3.37.0.md`）；
  门计数 226（**V3-16e 扩展指导 demo 族 ⑧材料 v3.36.0** 门
  226 全 PASS【V3-16 相位 E/7 = build 章节第二支；**内核零变更**——
16a 的 scene/panel_click/索引全复用，纯内容 + 工具链增量 + **内
核 1 行×10 = demo 恒锁定**【初 3 处 + canary RAW diff 捕获 7 处
【C 相机会话态 = 根】——物理锁窗 flap（失焦/OS 释放）吞注入事
件 = 5/5 复现的"随机脱轨"红鲱鱼源，demo 确定性环境无关化；12
处 relativeMouseMode() 读取审计全表，2 处有意不门控】】：**guide_
materials 25383f 07:03**【scene = 30×26 平台 x0..29 z-25..0 顶
y54 正午 + SURVIVAL【收集面——真破格时长/磁力收集/E 面板展示】+
预置 wooden_pickaxe h2 + 8580 cells；**7 biome 床 33 标本** = B1
森林【橡木 3 + 草 2】/ B2 沙漠【仙人掌 2 + 砂 4】/ B3 针叶林【云
杉 2 + 雪 3】/ B4 矿脉【石出露 4×2 depth-1 + 煤 2 铁 1】/ B5 花
田【葱绒/矢车菊/郁金香 各 2 non-solid】/ B6 羊毛【羊毛 3 + 荧石
2】；tour = B5 六花 1f tap → B4 **ore 先 stone 后**【单拍链破 3
格修复形 PITS 417⑮】→ B6 → B2 → B1 → B3 → E 面板 1020f 展示 →
C 第三人称四面巡视 → 收束；终态钉 33 全破 + 保留格（出露 x18
双层 + 树干 y55/56 层 + (9,53,-5) 雪地板 67% 部分破）+ 地板零
挖 + 零实体（33 drop 全收集）+ 库存精确 + 终姿 (15.5,-1.5)±1.0
hp 20】+ **22 轮根因迭代（v3.1-v3.22）= PITS 417 二十二坑**【ENT-7
镜像模型 / 探针协议 / 锁 flap / AABB pin 死路 / 花 tap DDA 边界 /
g139 参数 / 旧树重建纪律 / STAND-ON 踩层 / aim 面带 / tour×AABB /
探针 pos≠世界 pos / cell 范围读反 / **demo 确定性 = 物理锁读取全
门控（C 相机会话态捕获）** / 掉落 120s 消散 + 磁力纯水平 / B4
链破工具切换时序 / aim 角点 DDA 跳格 / rest-entry 短走 / 磁吸速
度模型 / 自家树干 y55 拦体带 / 分段 trim 纪律 / 角进入速度向量
模型 / 新增 leg 必过审计；分段链 11/11 全段 pos 偏差 ≤0.017m】
+ 工具链增量【demo_author _walk_dd/_walk_hold_for 全向量化 +
_coast 带位移 + 诚实落点 + walk_to 0.66m 可表达带 / 审计脚本族
【碰撞 + 33 首 solid + 磁吸 1f 模拟 + 间距分级】/ **分段前缀验
证用户定案形 ≤30 段 = 11 段**】；2998/2998【内容相位零新增 +
banner re-pin 1】+ S1 第 107 次【f60 ×2 ≡ base19 + banner 零像素
复验】+ canary 4×2【新新 RAW EXACT + **新≡旧二进制（tm_v335
v3.35.0）RAW+savenorm EXACT = 锁定修冷路径位级证明**】+
guide_materials ×2 RAW/savenorm EXACT【gmA≡gmB】+ index 6 条
boot 交叉检 OK【--list-demos：文件 + strict load + SIM 门 +
length 25383 匹配 + scene 存在】+ **性能 A/B 同档**【旧 = 00cb62a
v3.35.0 worktree + g139 双树 27 markers：banner 实证 v3.35.0/
v3.36.0 + OW 900f 无输入邻窗复跑定档 upd med f300/f600 0.407/
0.412 vs 0.386/0.387 同档 + render/swap 同档 + changesApplied
9/3/1 逐位 + **终档跨树 savenorm EXACT ×2【三方 = 结构性零成
本】**】；详见 `docs/archive/phase-3.36.0.md`）；
  门计数 225（**V3-16d 扩展指导 demo 族 ⑦皇宫 v3.35.0** 门
  225 全 PASS【V3-16 相位 D/7 = build 章节首支；**16d 拆两版用户定
  案**（v3.35.0 = ⑦皇宫 / v3.36.0 = ⑧材料）；**内核零变更**——16a
  的 scene/panel_click/索引全复用，纯内容 + 工具链增量；**用户在场
  定案简化 = 100 块（92 墙 + 8 塔）**，内圈地板 38 块 CUT【走位漂移
  0.02-0.07m/leg（fps 函数）开放路径累积 0.5-1.1m > 1-m 格 aim 容差
  0.5m + 预计算输入无法自校正 = 结构性边界，记偏离】】：**guide_
  palace 19536f 05:25**【scene = 21×18 扩台平台 x0..20 z-13..4 顶
  y54 正午 + creative flag + 8301 edits；开场第三人称 + 双层围墙
  92【t1 stone_bricks + t2 terracotta_yellow，门洞 x8/x9】+ 四角塔
  8 = 垂直-only 角循环【B 单按 fly ON → 45f 升 3.0m（脚 57.0 眼
  58.62，65f 眼 59.95 超 kReach 4.09 = 0/8 反解）→ aim t2 顶面
  2.2-3.0m → fly OFF → 0.1-m 墙线地面走到下一角】×4 + NW→NE 走线
  z-12.0 外圈北绕行【v9 z-10.5 北墙隧道 + v10 z-9.0 东墙隧道双门内
  捕获 = PITS 416⑫】+ 航拍展示 2 + 四面巡视 SE 落地即出】+ **工具
  链增量**【demo_author FLY 7.12 实测 + walk_leg(fly) + sweep_gradual
  + fly_toggle side-car + demo_fly_patch.py dmo 后贴器【pinned gzip
  字节 parity + no-op 自校】+ mk_scene creative 透传】；飞行 toggle
  全 gamepad B 单按【creative scene = 入场飞行根因 PITS 416①，无墙
  钟窗 sim 帧确定 = 双击 flake 族结构性免疫】；终态钉 100 块 + 零
  stray + 平台零挖 + 零实体 + 终姿 (8.55,54,3.8) yaw 12.566 = 4 扫视
  对之和】；2998/2998【内容相位零新增 + banner re-pin】；S1 第 106
  次【f60 ×2 ≡ base19 225272 B + banner 零像素】+ canary 4 EXACT
  【sim 2 不 bump——B toggle 仅本 demo】+ guide_palace ×2 RAW
  【487726 B】/savenorm EXACT + **性能 A/B 同档**【旧 = 7e4a1a2
  v3.34.0 worktree + g139 双树 27 markers：banner 实证 v3.34.0/
  v3.35.0 + OW 900f 无输入三窗 upd 0.577-0.642 vs 0.636-0.714 同档
  + render 同档 + swap 15.0-15.1 同档 + changesApplied 9/3/1
  【old1 win2=2 = 旧树自身 run-to-run real-dt 域】+ **终档跨树
  savenorm EXACT ×2** = src/ 逐文件恒等仅 banner 差的结构零成本最
  强形】；PITS 416【十三坑：creative 入场飞行 + 双击墙钟窗 flake /
  飞行 7.12 vs 6.88 名义 / 脚手架 step-up 死路 / 帧停诊断 + autosave
  覆写陷阱 / scene inventory 严格对象形 / dmo 后贴字节 parity / demo
  纯注入 = 用户鼠标仅帧节奏例外 / checker stray 名称比 / 飞行 aim
  双坑【kReach 超 6cm + track 高度不同步】/ 游戏窗焦点臂杀手
  【isolate_win + grep finished】/ 走位漂移 fps 函数 / 走线墙内隧
  道双捕获【逐线三轴核】/ 集合元数核对【3-tuple vs 4-tuple】】）；
  门计数 224（**V3-16c 扩展指导 demo 族 ③完整房子+床 v3.34.0** 门
  224 全 PASS【V3-16 相位 C/7 = day1 章节 ③ 一支，**day1 ④⑤⑥③ 全 4
  支完成**；**内核零变更**——16a 的 scene/panel_click/索引全复用，纯
  内容 + 工具链增量】：**guide_house 18875f 05:14**【scene = 12×12
  平台（x0..11,z-11..1,顶 y54）+ 工作台 (1,54,-1)【**门内捕获⑥：原
  (0,54,-3) 与出生点 xz 重叠 = 静默顶 y55 全链死——移格 + 场景
  journal blocks/tables/air 三处同步**】+ 夜 0.75 + h0 planks 36/h1
  wool 3；**定案结构 = 床预制先做**【夜窗时序面：sleep f5794 ≪
  10800 余量 5000f】→ 一段墙 9 + 二段墙 9【地面顶面 aim，全版稳
  定】→ 脚手架 S1/S2 + 唯一 step-up 链 → S2 顶 middle x2 + north
  x2【elevated 眼 y57.62】→ 屋顶 walk 北行 x3-5【二段北顶面
  t=|v|】→ 南行 x5/x4【二段南顶面——y57 floor-crossing 须过
  middle 空格】+ middle x5【链 +X 面，**aim 陡化 = 捕获⑤**】→
  4-hops 下行【**W 提前释放 = 无坠漂，捕获③**】→ 落点原位脚手架
  双挖【净 0 块】→ 室内 middle x3/x4【链 +X 面，**长 leg 目标过
  补偿 = 捕获④**】→ 门缺口列南 x2/x3【middle +Z 仰面——南 x3 二段
  门缺口无顶面 = 唯一可行面，捕获②】→ 床 place_ahead (4,54,-5) +
  **Slept at the bed**【夜跳 dawn】→ 黎明巡视【四面 walk-around +
  日出】；终态钉 house 30 planks y54 9/y55 9/y56 12 零 stray + 床 +
  respawn (4.5,54.5,-4.5) + h0 3 + 零实体 + hp 20】+ **工具链增
  量**【demo_author walk_leg 尾参 y/hold【step-up 抬离 + 短跳 W 释
  放，既有 demo 零影响】+ mk_scene tables/furnaces 容器态透传】；
  2998/2998【内容相位零新增单测——init 交叉检查 4 条目全量 boot 复
  验】；S1 第 105 次【f60 ×2 ≡ base19 + banner 3.34.0 零像素复
  验】+ canary 4 EXACT【3.34.0 二进制复跑】+ guide_house ×2
  RAW/savenorm + 性能 A/B 同档【旧 = 477082c v3.33.0 worktree +
  g139 双树：OW 900f 无输入三窗 upd/render/swap ×2 跑全同档 +
  changesApplied 9/3/1 逐位 + 终档跨树 savenorm EXACT = 结构性零成
  本】；PITS 415【七坑：出生点容器重叠静默顶出 / 地面眼侧底面截断
  = 屋顶可行面谱 / 坠腿 W 漂 / 长 leg 损耗 0.4-0.5m / 屋顶 walk z
  stop 0-0.5m = 1cm 边距生死 / 容器态三处同步 / gzip 资产 Python 读
  0x8b】）；
   门计数 223（**V3-16b 扩展指导 demo 族 ⑤⑥ v3.33.0** 门 223 全
  PASS【V3-16 相位 B/7 = day1 章节 ⑤体力 + ⑥回血两支；**内核零变
  更**——16a 的 scene/panel_click/索引全复用，纯内容 + 工具链增
  量】：**⑤ guide_food 18262f 05:04**【scene guide_food：6×4 麦田
  （farmland 24 格 y53【平台挖洞——**同格 journal 重复点名拒收**的
  门内捕获②】+ wheat y54：wheat_7×8 可收 + 年轻梯度 ×16【wheat_6×5
  / wheat_4×5 / wheat_2×4 / wheat_1×2——帧锁定生长 360 拍/级 roll
  在 demo 期间视觉长熟 = 教学细节，f3000 后全熟 = 后方也硬度 0】）
  + player (0.5,54,0.5) 起姿 yaw 2.5 朝空旷侧【**门内捕获①：起姿
  朝麦田 = f0 捕获点击 hold 尾部瞬破 3 株**——5f LMB = f0 捕获
  （!locked return）+ f1-f4 locked 挖掘，硬度 0 作物瞬破；f60 无
  demo 对照跑完好 vs demo f300 缺株二分定位；16a pilot 起姿朝树 =
  硬度 2.0 无瞬破未暴露】+ hunger 10 / 空库存；timeline 249
  actions：巡视 → **逐格收割 8 株**【**1f tap = 恰 1 破**——门内
  捕获③：2f tap = 2 破帧顺破射线后方（f3046 实证 (2,-3) wheat_5
  被顺破 = wheat_1 混入库存污染合成节奏 h1 wheat_1×3】→ 周长收集
  → E 面板面包 ×5【16 麦耗 15 剩 1】→ **进食 ×2**【RMB hold 100f
  ≥ 1.6s 通道 96f，hunger 10→20 满 + sat 12→衰减 8】→ 满条巡视收
  尾；**终态钉** h0 麦 1 / h1 面包 3 / sel h1 / hp 20 / hunger 17 /
  sat 8【8 tick 衰减确定性值】/ 田 16 株全熟 / farmland 24 完好 /
  z-1 行 + z-4 x2,x3 空 / 零实体】+ **⑥ guide_regen 18344f 05:05**
  【scene guide_regen：5 格石柱 (10,54..58,-8)【**5 落差台 = fall 5
  − offset 3 = 2 伤害**的精确教学几何】+ player 柱顶 (10.5,59,-7.5)
  + hunger 14 + **h0 bread ×2**【场景预置 = guide 的 prepared start
  面】；timeline 82 actions：柱顶巡视 → **走下台**【walk_leg 1.6m
  越台缘 + 自由落体 ~50f，hp 20→18】→ 落地观察 → 进食【hunger
  14→19 sat 6】→ **回血等待**【10s 门 + 2×4s tick = hp 18→20，每
  半心耗 1 饥饿——自然回血完整教学面】→ 满条第三人称收尾；**终态
  钉** hp 20 / hunger 13 / sat 2 / h0 面包 1 / 落点 (10.5,54,-10.04)
  / 柱 5 格完好 / 零实体】+ **工具链增量**【**capture() 2f 化**
  （down f / up f+1 = 零 locked-mining 帧——场景起姿任意安全；16a
  pilot 已 author dmo 不受影响）+ 旧分段 walk_polyline 死码清除
  （引用已改名常量 = 雷）】；2998/2998【内容相位零新增单测——init
  交叉检查 3 条目全量 boot 复验】；S1 结构免疫第 104 次【f60 ×2 ≡
  base19 + savenorm EXACT + banner 3.33.0 零像素】+ canary 4 EXACT
  + **⑤⑥ ×2 RAW + savenorm EXACT** + 终态断言 + **性能 A/B 同档**
  【旧 = 75266af v3.32.0 worktree + g139 双树 27 markers：OW 900f
  无输入 PERF-WIN 三窗 upd med 0.559/0.588/0.585 vs 0.537/0.570/
  0.564 同档 + render 0.584/0.683/0.651 vs 0.585/0.666/0.624 同档 +
  swap 15.33/15.22/15.24 vs 15.34/15.24/15.31 同档 + changesApplied
  9/3/1 逐位 + 终档 savenorm EXACT = 内容相位结构性零成本；**门内
  捕获④ = perf cwd 陷阱**【`;` 后 run 用 B 的 cwd 二进制 = 假
  A/B，显式全路径重跑才入档】】；PITS 414【四坑：f0 捕获尾部挖掘
  / scene journal 同格重复 / 1f vs 2f tap 硬度 0 连锁 + 年轻麦 f3000
  全熟 / perf A/B cwd 陷阱】）；
  门计数 222（**V3-16a 扩展指导 demo 族：数据层 + scene + panel_click
  + pilot ④ v3.32.0** 门 222 全 PASS【V3-16 相位 A/7 = 10 主题 3-10
  分钟级教学 demo 族的内核 + 工具链 + 首支 pilot ④ 挖矿打造工具】：
  **scene 世界 spec 第三形**【`{type:"scene",name}` → committed 确定
  性存档资产 assets/demos/scenes/<name>.json 只读 = 观察红线结构根；
  tryLoadSave scene 分支 + replay setup 存在性点名 + main 桥接不碰
  saveSlot（--save 可组合 = 退出写回放结果）】+ **panel_click 事件**
  【几何无关格地址：Kind 尾增【record tap 永不产生 = author 独占】+
  panel/slot/button 词表严格【0..35 三面板共享 + 100..103 E 2×2 +
  110 out + 120..122 furnace + 200..208 table 3×3 + 300..323
  creative】+ 编解码/展开/script 拒收【40B 无 panel 字段】+ resolver
  = 开面板检查【panel id 0 三开态 Inventory|Table|**Furnace**——门内
  捕获②③】+ layout rect 中心【FurnaceLayout 共享格——门内捕获③】+
  真实 Input closure 合成点击 + 错误串 = 回放 ERROR 行】+ **索引数
  据层**【index.json {demos:[{category,seq,mode,tags,file,
  length_frames}]} 封闭键集 + 5 章词表 kDemoCategories【day1/build/
  dimension/survival/coop 4+1 定案】+ seq 类内连续 + init 每次 boot
  loadDemoIndexChecked 全量交叉检查【文件存在 + 完整 strict load +
  SIM 门 + length 匹配 + scene 存在】+ --list-demos 独立无头旗
  【mm:ss @1/60 + 空章 "(empty — the later face)"】】+ **工具链**
  【tools/mk_scene.py 场景手术【fresh 基线 + spec 变异 + gzip_pin 重
  序列化幂等双跑字节恒等】+ tools/demo_author.py Guide DSL【track
  状态 + capture/look_at/look_ground/place_ahead/open_ahead/
  walk_polyline 轴对齐/mine/panel/panel_collect/tap/click/select +
  at() 零 wheel 延长】+ tools/scenes/ beat 脚本】+ **pilot ④
  11387f 03:09**【scene pilot_mine【12×12 平台 y50-53 实心 + 树 6 +
  叶冠 + 矿排 z-9 煤 2 铁 1 石 8【x0 空 = 穿越口】+ 砂柱 2】+
  timeline 488 actions：砍树 5【留顶格】→挖砂 2【裸手 0.75s——门内
  捕获⑫】→E 面板木板 ×20→工作台→**相对放置**【面朝 1m 前——绝对格
  1 格漂移死根】→木棍 8+木镐→**逐格贴线挖矿 11**【行墙挡横向视线】
  →熔炉环 8→**熔砂 ×2 玻璃 10s×2**【燃料余燃至 f10846 = 终态空炉
  确定性】；终态钉 h0 煤 2/h2 铁 1/h4 镐 dmg 11【门内捕获⑭ mobs 误
  击 +2 排除】/h5 木板 9/h8 玻璃 2 + 表(5,54,-7)+炉(4,54,-7) + 零
  实体 + hunger 17 + time 0.4163】；**2998/2998（+11 V316aDemo：
  词表/展开/编解码/拒收族/script 拒/resolver 面/scene/索引拒收/交叉
  检查五面）**；S1 结构免疫第 103 次【**f60** ×2 ≡ base19 逐字节 +
  savenorm EXACT + 旧树 v3.31.0 f60 亦 ≡ base19 三方闭环——门内捕
  获⑯：base19 锚 = f60 非 f900【时钟 10:50 反解；900f = 15937px 假
  DIFF 太阳/树冠/时钟】】+ canary 4 EXACT【bump 后复验 ×2 RAW +
  savenorm——sim 2 不 bump 执法】+ **pilot ×2 RAW + savenorm EXACT**
  + 终态内容断言 + **S6 五面 rc 1 点名**【缺 dmo / length 错 / 未知
  category / scene 缺 / sim 错单测】+ **性能 A/B 同档**【旧 =
  1f36bf2 v3.31.0 worktree + g139 双树 27 markers：banner 实证 + OW
  900f 无输入 PERF-WIN 三窗 upd med 0.564/0.576/0.599 vs 0.576/
  0.581/0.590 同档 + render 0.579/0.628/0.658 vs 0.628/0.693/0.739
  在旧树 2× spread 带内【0.698/0.721/0.736 环境漂移实证】+ swap
  15.3/15.2/15.2 vs 15.2/15.2/15.1 同档 + changesApplied 9/3/1 vs
  9/2/1【win2 = real-dt 抖动带 门 207 先例】+ 终档 savenorm EXACT =
  结构性零成本】；**PITS 413【十九坑全 pilot authoring：f0 捕获 /
  关面板不重锁 / look 符号 / 硬编码帧×动态行走重叠 / 斜行子轴 4× /
  walk_polyline cursor 不同步 / REG 2.5f 标定 + stop margin / 放置
  瞄地面 / 相对放置 / 行墙挡视线 / 磁吸 (1-d/2.5)² 衰减 / 工具态破
  碎时长 / 续挖穿平台 / mobs 误击耐久 / furnace 共享格三开态 /
  base19 f60 / --frames = demo+500 / journal 同态移除 / scene 完整
  性约束】**）；
  门计数 221（**V3-12c2 断线恢复 REJOIN + format 33 players[] v3.31.0**
  门 221 全 PASS【V3-12 全 4 相位收官 = 矩阵收官项】：**format 33
  players[]**【root player + inventory/inv_grid 迁入 per-player entry，
  entry 0 = primary 镜像 applySave 主路径零改 + entries 1.. = 远程玩家；
  三面 version lie + kSavePlayerCap 8 + 序列化 fallback】+ **末地 XP
  orb 持久化**【end_xp_entities 恒写，10d1 后移复议兑现】+ **REJOIN
  快照**【save 形 WELCOME = 磁盘档 + 会话计数族 {weather 5 字段含双
  splitmix 流 / spawnCounter×3 / particleBreakCounter} + 活粒子 +
  per-player 会话计时器族——全 presence-gated on-disk 不变】+ 重连
  流程【持久 listener + 中会话非阻塞 accept + startFrame 采纳 + 重连
  者 = 新体 D25】+ **Join/Renumber CTRL 广播**【slot 重编号行随玩家
  移】+ **net 主机抑制幽灵**【载多玩家档 stale 幽灵 segfault 修】+
  feedJournal 哈希 live-diff + respawn 精确 float【≤32 int cell 0.5-y
  丢失修】+ **mob-quiet 合同 D24**【活 mob 在场 = 中会话 rejoin 点名
  拒收，全 mob 快照后移】；门内捕获八坑全 PITS 412【Json(bool) 指针
  陷阱 / legacyShape-format 矛盾 / respawn 0.5-y / slot 重编号 ring
  越界 / barrier 停滞 accept 节拍 / client renumber 无 drop / net 主机
  幽灵 segfault / feedJournal 原始 cell】；2987/2987（+13）；结构免疫
  第 102 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT + on-disk 无 net
  段】+ canary 4 EXACT【sim 2 不 bump】+ 迁移臂【32→33 值保真
  pos/yaw/34 blockEdits/inventory】+ **REJOIN 臂**【slot 2 of 3 @ frame
  366 + 三向哈希 f600 ad509c664ccdeb4b 逐字 + 零 desync】+ S6【listen×
  save 转正 + mob 拒收命名】+ 性能 A/B 同档【旧 = d316cfc v3.30.0 +
  g139 双树：OW 900f upd 在旧树噪声带内 + changesApplied 9/3/1 + net
  自成本 +~0.07ms/帧 sub-ms + 结构零成本 solo】；详见
  `docs/archive/phase-3.31.0.md`）；
  门计数 219（**V3-12b 2 人多人 PoC v3.29.0** 门 219 全 PASS【矩阵收官前最后一版 = 主机权威 lockstep 全实现，设计稿 §4 全采纳】：**net/ 新目录 ~1200 行零新依赖**【POSIX TCP 无 net 线程 + 流重组 feed/drain 缝 R16 + magic 破点名 + HELLO 四指纹【TM_VERSION/sim/assetFNV assets 树排序 FNV/simConfigHash sim 键固定表——world.seed 豁免【WELCOME 种子 = 主机权威】+ render.* 豁免【dt 广播归一】】/ WELCOME fresh = 仅 seed 零字节世界传输 / FrameState 40B【keys u64×2 + buttons 3 + mouseDx/Dy raw f32 零量化 R4 + Ax/Ay R8 面板落格 + wheel + locked R18 + textLen 恒 0】/ D=2 无预测 38-42ms / **状态哈希字段清单**【§2.3：frame/day/weather/每玩家全态 + 会话计时器 + 36 格库存 + 效果/每维实体插入序含 mob rngState/每维 journal 全集/spawnCounter×3/粒子/fires】每 30 帧双向交换 + 300f DEBUG 行 + 不符点名退出】；**player 多人化重构（双别名最小方案）**：m_players + m_localSlot + m_player raw pointer primary 别名【354 处零改动】+ PlayerSession 吸收 10 成员族 + 14 引用别名绑 session 0【~430 处零改动】+ pass 归属二分【primary 锚不动：mob 目标/生成/教程 actor 门 D12/龙/portal D9；×N 循环化全 sim 覆盖：物理【R18 锁镜】/生存【死亡计数 per-player + 声/释锁本地 D8】/效果/beacon/骑乘 dismountRideFor/珍珠冷却/交互 17 函数 For 化/拾取磁吸三拾取【最近玩家 + 逐玩家接纳】/眼接触每人 gaze/箭扫掠任一玩家/面板 E=本地玩家 R17/despawn 任一近处留/渲染 local 化 F3+HUD+死亡屏+手臂+雨盒+雾】+ per-player aim【solo 相机路径位级 / net 第一人称形 D17 门注入】+ R2 simTime 2 处【Space 双击 + 库存双击，solo 原文位级】+ R10 xpSeed 盐 kSaltPlayerXp{0, A7 首空位} + R9 出生点 i 回绕；**streaming 回退门修正**：pool.pendingCount()【本机吞吐 = 静默 desync 根】→ streamPending.size() 共享账本【盘锚经 m_player 别名自动 = primary 零改动】；**host/client 双循环**：单 runGameplayLoop + net 钩子【主机 poll + **lockstep 屏障**【等客户端 INPUT[N−D] 水印——无头主机快跑吃冷零输入 = 门内捕获 desync 根，因果链 N−D<N 无死锁】/ 客户端 waitPacket 等包阻塞模拟 + 帧号失序点名】+ 断线移除【主机 EOF/**send ECONNRESET 同形**【client 干净退出 = RST 非 FIN】→ 库存 100% 掉落 + 落乘 + 效果清 + solo 续跑 R19 / 客户端见主机 EOF = 全退 D2】+ CLI --listen/--connect/--script【demo 时间线第四消费方 = 确定性输入，× demo 族互斥 + --connect×--save 点名 R7 + --new 净主机合法形】；format 32 零 bump D13 / sim 2 不 bump canary 4 EXACT / 偏离 D1-D20【D16 净世界 fresh only【save 形 WELCOME = 12c 重连面点名】/ D17 net aim 第一人称形 / D18 远程体静态姿态【swing VBO 单实例】/ D19 window parity = config 请求几何【WM 平铺竞态豁免】/ D20 client 退出 = RST】；2974/2974（+10 NetProto 8 + NetSession 2：codec 往返/40B 布局/截断拒收/重组分裂粘包/magic 破/FNV/assetFNV 稳/simConfigHash parity【render 豁免实证】）；结构免疫第 100 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——净面全冷 m_net null + size 1】；**S2 双进程 headless 锁步三臂**【无输入 600f 无火种子 11 ×2 run：两进程 net hash f0/f300 逐字同 + 主机档 savenorm 跨 run EXACT + 各进程截图 RAW ×2 + 零 desync / 输入注入 ×2【host W 走 + A / client S 走 + LMB 挖掘 65f，mobs-on】：哈希逐字同 + **client 挖掘经中继落主机 journal [0,25,10] air = 跨进程世界收敛铁证** + 双玩家位移 / 断线 ×2【client 300f 退出 = 确定性断线】：player 1 removed f302 + 起始库存 20 件 100% 掉落 + 主机续跑 600f + 主机档跨 run EXACT】；S6 八面点名【sim=3 假 HELLO / magic 破 / 变异资产 client / walk_speed 9.9 config / width 1024 window / --connect×--save / --listen×demo / 端口占用 bind 全 rc 1 点名】；性能 A/B 同档【旧 = a8259c8 v3.28.0 + g139 双树：banner 实证 v3.28.0/v3.29.0 + OW 900f 无输入：PERF-WIN 三窗 upd med 0.524/0.560/0.581 vs 0.544/0.582/0.586 同档 + render 0.556/0.674/0.637 vs 0.564/0.666/0.656 同档 + swap 15.3 同档 + changesApplied 9/3/1 逐位 + 终档 savenorm EXACT 零 format 最强形 = 多人化重构的 solo 路径（净面全冷 m_net null + size 1）结构性零成本；净自成本（新树 mobs-off 600f）：solo upd med 0.574/0.587 vs 2P 主机 0.642/0.638 = +~0.06ms/帧（player-2 sim pass + 环 + socket，sub-100µs 同档），render/swap 同档】；PITS 410【九坑：client 环槽 store 偏 1【收到主机帧态属帧 f−D 须存 ringSlot(f) 非 f%3——主机侧恰合客户端差 1 = 主机玩家输入晚 1 帧，f150 哈希点名抓获，纪律 = 环槽写读对称性用消费帧验证】/ 主机快跑屏障 / RST≠FIN / WM 平铺 / uiScale HELLO 时序【client 握手先于 buildScene】/ seed 豁免 parity / 无火种子扫描【fire real-dt 域 PITS 385 族】/ --new 净主机 / 起始库存 per-session【netAddPlayer 空 Inventory = 断线零掉落静默，fillStarterInventory 提取共享】；详见
  `docs/archive/phase-3.29.0.md`）；
  门计数 218（**V3-12a 多人设计定案 v3.28.0** 门 218 全 PASS
  【矩阵最后项首相位 = **纯文档版**，v3.0.0 开启版同款零代码零模
  拟面】：设计权威入仓 `docs/V3-12-MULTIPLAYER-DESIGN.md`（390 行，
  代码引用 文件:行 实证——方案 1 主机权威 lockstep / 时间源 = 主机
  广播 clamped wall dt raw f64 位 / POSIX TCP 协议 schema / Player
  双别名最小方案 / streaming 跨机 2 处修正 / 12b 范围 + 门臂定案 /
  R1-R20 / D1-D15）；编排者裁定 12b = v3.29.0 门 219（侦察门号顺
  延修正）；S1 结构免疫第 99 次【≡ base19 逐字节 ×2 + savenorm
  EXACT——banner = F3 文本面零像素，v3.0.0 banner 先例同款】/
  canary 4 ×2 RAW + EXACT【零模拟面执法】/ 性能 A/B 同档【旧 =
  3f9ae83 v3.27.0 + g139：banner 实证 + 二进制差异仅 F3 文本串——
  OW 900f PERF-WIN 三窗 upd med 0.563/0.663/0.649 vs 0.520/0.610/0.580 同档 + render 0.562/0.744/0.726 vs 0.543/0.682/0.602 + swap 15.3 同档 + changesApplied 9/3-2/1【win2 = streaming 边界 real-dt 域，门 207 先例带】+ 终档 savenorm EXACT = 零性能面实证】/
  2964/2964（banner re-pin 1 项零新增）；详见
  `docs/archive/phase-3.28.0.md`）；
  门计数 217（**V3-10d2 召唤与复杀 v3.27.0** 门 217 全 PASS【V3-10
  全 4 相位收官，矩阵仅剩 V3-12 多人】：**crystal_base 块旗**
  【strict bool 缺省冷，obsidian/bedrock/出口双帧 4 块置 true】+
  **requires_crystal_base**【end_crystal 独占】= placeBlock 数据门
  放置规则【零物种 switch——end_crystal 生存可放置，10d1 配方闭环】+
  **蛋 blast_resistance 3**【晶爆 r3 局域 1.0 < 3 存活 = MC 蛋近不
  可晶爆毁读，门内发现】；**召唤** = 4 出口面晶（kEndSummonFace-
  Slots：±X = arena 出口晶算数 + ±Z worldgen 缺席只能玩家放置）∧
  无蛋 ∧ 无龙 → 60f 倒计时（任一损失取消）→ 4 晶引爆【相邻爆波
  及 = MC 4 晶同爆读，门内实证 2 shatter 行 + 2 波及】+ 蛋计时清
  除 + 缺位塔晶回写（已载 chunk only）+ 显式 60f 复生；**败亡旗**
  【首杀置位不清除重载复位——10d1 生成门「无蛋→生成」= 首访读，
  门内捕获破蛋 60f 无召唤复生 f381 实证】；**蛋 60s 会话重生**
  【玩家破蛋 → 3600f 回写 (0,54,0)，重载复位 = D7】；**复杀 XP =
  8**【单 8 值 orb——MC 500/12000 比例 1/24 × 200 的 D5 读；首杀
  200 burst 不变】；--dragon-damage 每生成施加【单次生成行为不
  变，同跑可走全循环】；F3 第 21 行 dragon【none/spawn Nf/orbit/
  strafe/perch/ascend N/240/summon Nf/egg/egg respawn Nf——全英文
  零新字形，528/528 满区不碰 R7 规避】；format 32 不变全会话态 /
  sim 2 不 bump canary 4 EXACT / 块 135 不变 / 零 config；2964/
  2964（+5：DragonSummon 4 + DragonLine 1）；结构免疫第 98 次
  【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——召唤/放置/蛋门全
  冷】；S2 召唤+复杀臂 = authored demo【f59 杀1 + 200XP burst 23
  orb 逐位 / f321 破晶【蛋 br3 存活】/ f322 破蛋 → f3922 调度 /
  f340-373 三面晶放置 / f373 summon armed / f433 sequence complete /
  f493 杀2 + **8XP 单 orb value 8 f558** + 蛋2】×2 RAW + 逐字 +
  S2a 无输入回归（summon 行 0 = 门惰性）+ 10d1 三臂回归全同
  【kill f59 + 200XP / 破晶 f151→strafe f152 + 火球逐位 / 重载蛋
  在无复生】；S6 十六面点名【10d1 十四面复验 + crystal_base 字
  符串 + requires_crystal_base 数值 2 新面全 rc 1】；性能 A/B 同档【旧 = 94dc3d9 v3.26.0 + g139：banner 实证 v3.26.0/v3.27.0 + 双场景——OW 900f 无输入：PERF-WIN 三窗 upd med 0.561/0.562/0.571 vs 0.556/0.571/0.573 同档 + render 0.619/0.656/0.661 vs 0.630/0.697/0.638 + swap 15.3 同档 + changesApplied 9/3/1 全逐位 + 终档 savenorm EXACT 零 format 最强形；末地战斗 600f（mobs-on 变体，双侧龙在场）：upd med 0.870/1.017 vs 0.841/1.023 同档 + render 0.502/0.584 vs 0.503/0.569 + swap 15.2 同档 + ents 0.39/0.46 vs 0.36/0.47 同档 = 10d2 增量（放置门/蛋/召唤/F3 全冷）无可测自成本】；PITS 409【五坑：负 cell 中心 -N+0.5 非
  -N-0.5【10d1 kEndCrystalSlots/kEndTowerSlots 负侧偏 1 格静默——
  普查走整数 cell 词表故玩法正确，箭碎扫掠 floor(中心) -X 侧测错
  格；10d2 面晶词表单测抓获，词表修正后 10d1 全臂回归同值】/
  无蛋 ≠ 首访 / demo 同帧 down+up 死点击 + hold 续帧重新取目标
  【破晶→续帧自动破蛋 = 一 hold 两用】/ demo 旋转 dy 逐目标累计
  / 门脚本 /tmp 路径被重写】；详见
  `docs/archive/phase-3.27.0.md`）；
  门计数 216（**V3-10d1 末影龙核心 + 首杀闭环 v3.26.0** 门 216 全
  PASS【矩阵唯一真大项首相位 D1/2，龙 boss = 第 16 mob 纯数据核心零
  物种 switch】：**dragonFlight 三态**【runAi flying 分派最顶纯新分
  支 ghast/bat 位级红线：盘旋定心 30【门内裁决 40+player-pull 恒过入
  场点 → 30 移 pull】/侧移 3.5s + 火球 2.5s 冷却/驻坐出口锚 + 咆哮
  1.25s → 玩家脚位吐息云 + 三起飞 连吐 4/离 150/累计伤 >50；流契约
  每帧 ambient 1 抽 + 跨圈帧恰 2 抽【strafe 命中亦消费 u2 = 门内重构
  纯函数 rollDragonLapDecision】】+ **水晶新块非实体**【6 固定槽
  4 塔顶 + 2 出口 D3 非 MC 10；break explode_radius 3 块自身引信 +
  无连锁结构性质 + shatter_on_arrow 箭扫掠消费箭 + 治疗源晶碎反伤
  10 + 晶上永久火 D9 零 churn + **普查卸载无关**【门内捕获 raw
  getBlock 未载 chunk 读 air = 0→6 漂假碎晶】】+ **龙息云零物理新实
  体**【r0+0.15·age；leavesCloud 尾参缺省 false 箭/ghast/珍珠位级红
  线；dragon_breath 3HP/s 玩家-only 效果 11→12 + icon 12】+ **首杀
  闭环 format 32 零 bump 最强形**【m_dead 帧蛋 (0,54,0) R14 0 帧
  差【门内捕获同帧 spawn+kill 漏账 = f119 复生死循环首跑实证】+ 升
  天 60f 飞 + 180f 悬停 + 23 orb = 22×9+2 = 200 整 D5 + wail + 240f
  延迟门移除；重载 = 蛋在无复生；末地 orb/云存档静默跳过 = 偏离记档
  format 33 后移 10d2 复议】+ **血条**【renderUi 段 186×8 十段 +
  「末影龙」字体 +3 = 433【扩展区 528/528 恰好满】+ margin 8→24
  门内裁名修 + 2s 升天淡出】+ **--dragon-damage CLI seam**【--explode
  孪生——龙战斗 demo 不可手编 = 耦合移动目标定案；管理旗互斥】+ 生成
  门 playerInEnd∧mobs∧无龙∧非蛋 → 60f → (0.5,58,0.5) kSaltDragon；
  块 133→135 / mob 15→16 / atlas 174→179 零移位 / 声音 71→75 / 效果
  11→12 / 配方 113→114 / 零 config；2959/2959（+29：dragon 族 27 +
  塔晶 1 + 无连锁 1）；结构免疫第 97 次【S1 ≡ base19 逐字节 ×2 +
  savenorm EXACT——末地全链 playerInEnd 门 + 数据旗缺省冷位级根】；
  S2 四臂【a 无输入末地 600f 龙轨道 + 血条 + enderman 共存 ×2 RAW +
  EXACT / b 破晶 demo 臂 shatter f151 → strafe f152 + 火球 f152/f303
  冷却逐位 + f363 回轨 ×2 RAW + 逐字【demo 存档红线：save 参考 demo
  的 --save 被 reset = 终态权威截图 + DEBUG 行】/ c 击杀仪式臂
  --dragon-damage 200：f59 死 + 蛋 + 23 orb f124..f234 逐位 + 终档
  恰 6 键 ×2 RAW + EXACT / 重载臂 蛋在无复生 + 血条缺席 ×2 RAW】；
  S6 十四面点名【配对 ×3/域 ×3/晶 stateful/wav ×3/效果/块 ×2/atlas/
  contact 全 rc 1 点名】；canary 4 ×2 RAW + savenorm EXACT【sim 2 不
  bump——全 OW 无末地】；性能 A/B 同档【旧 = 23c4e7c v3.25.0 + g139：banner 实证 v3.25.0/v3.26.0 + 双场景——OW 900f 无输入：PERF-WIN 三窗 upd med 0.594/0.548/0.586 vs 0.576/0.574/0.583 同档 + render 0.637/0.544/0.651 vs 0.617/0.640/0.654 + swap 15.3 同档 + changesApplied 9/3/1 全逐位 + 终档 savenorm EXACT 零 format 最强形；末地战斗 600f（mobs-on 变体）：旧（无龙仅 enderman）upd med 0.525/0.687 vs 新（龙 + enderman）0.905/1.012 = boss 自成本 ~+0.4 ms upd + ~0.1 ms render（beam/云/血条），swap 15.2 同档 + changesApplied 0/0 逐位】；PITS 408
  【八坑：init 交叉检顺序 / 数值累加器泄漏 / demo 存档红线 / 流送依
  赖锚点 / -1 哨兵 delta / 同帧 spawn+kill / 血条 margin / CJK 边界】；
  详见 `docs/archive/phase-3.26.0.md`）；
  门计数 215（**V3-10c 末影人 v3.25.0** 门 215 全 PASS【V3-10
  相位 C/4，**End 首个 mob** = neutral + 瞬移 + 携格，数据全旗核心
  零物种 switch】：**注视激怒**【eye_contact_range 48 = kEndFogEnd
  「看见 = 激怒」定案 + 5 连续帧零流计数眨眼复位 + game pass 全 AABB
  瞄准射线 + 瞄准块 t 严格遮挡 → m_angry + 30s 窗复用】+ **瞬移**
  【interval 2/6 严格配对存在性 = 能力门 + 动作非状态 MobState 零新增
  + 受击 100% damage 只置旗 update 固定槽帧序钉 + 流契约 8 候选 × 3
  抽 + 1 重掷 = 25 抽/尝试全败亦消耗 + 平静 ±16/±8 自位锚 / 激怒
  ±8/±4 朝玩家 12 点锚项目缩放 + executeMobTeleport game 缝：catch-
  UpDisk → 候选须空旷 ∧ 16 格内有地面【门内重写：下探穿固体掉台地下
  虚空静默 despawn】→ fall 复锚 + 落点音 + DEBUG；全败 swallowed 行】
  + **携格 10c-lite**【carries_blocks + 块 carriable 双严格旗缺省冷 +
  stateful carriable init 点名拒 + 集 {endstone, chorus_plant} + 摸每
  帧 4×3×4 dy 含脚下 x→y→z 定序 + 首格遮挡 + 放 6000 帧全局长拍 +
  死亡 100% 掉所携 + 0.9× 头顶立方 Opaque/Cutout 双 pass】+ **End
  池**【mob_spawning_end.json 单种族 = 10a 两相位槽消费，loadEndSpawn-
  Pool 下界 load 第 3 次消费 fail-fast】+ **掉落 pearl 0-1 + eye 0-1
  = 生存唯一来源**【10a 嵌眼/10b 珍珠两条记档闭合】+ xp 5 + 声音
  70→71 仅 enderman_teleport【init 对一切瞬移 mob 交叉检 wav】；
  format 32/sim 2 不变 canary 4 EXACT【无 --demo-force】/ atlas
  172→174 零移位 / 块 133 不变 / 零 config；2930/2930（+31 enderman
  族 26 + end 池 5）；结构免疫第 96 次【S1 ≡ base19 逐字节 ×2 +
  savenorm EXACT + 恰白名单 3 键——末影人全链 playerInEnd 门 + 数据
  旗缺省冷位级根】；S2 无输入末地臂 600f【spawn 4 + provoked ×2 +
  teleported ×8 + carried ×4 = end 段恰 4 air 格 + ×2 RAW + 逐字】+
  **火杀 demo 臂**【chorus 点火 y53 脚级严格重叠【y52 火不点燃 PITS
  407②】+ 双点火覆盖战斗【burn 39 伤 < 40 HP】+ death f1016
  (37.695915, 53.306664, 3.944854) 逐字 ×2 + 所携 endstone x1 掉落
  逐字 ×2 + pearl/eye roll 0-0 合法 + teleported ×51 + ×2 RAW + crop
  目检】；S6 七面点名【池缺文件 / 池未知 mob / interval min>max /
  eye 非数 / wav 缺失 / carriable stateful / drops 未知 item 全 rc 1
  点名】；性能 A/B 同档【旧 = e2e2071 v3.24.0 + g139：banner 实证 v3.24.0/v3.25.0 + PERF-WIN 三窗 upd med 0.307/0.352/0.315 vs 0.366/0.349/0.334 + render 0.387/0.407/0.371 vs 0.455/0.433/0.379 + swap 15.8 同档 + changesApplied 9/3/1 全逐位 + 终档 savenorm EXACT 零 format 最强形】；PITS 407【七坑：demo
  引用槽永不回写 = 读 slot 假测量【误判 mouse_move 无效 2h，g213
  复跑 12 格嵌入反证】/ 火脚级 / 拾格带含脚下 / 遮挡首格语义 / 下探
  虚空 / 无头截图 679×744 非窗口 1280×720 / 按住 LMB 挖准星所指】；
  详见 `docs/archive/phase-3.25.0.md`）；
  门计数 214（**V3-10b 末地内容族 v3.24.0** 门 214 全 PASS【V3-10
  相位 B/4，10a 最小 fill 换真内容 + **项目首个投掷物**】：**基岩
  洋**【全维 y[0,4] 实心带 = 下界地板逐字镜像，非流体海零 churn；
  跌落死因 Void→Fall【措辞字体表内零字形】+ 珍珠可落洋面 = MC 逃
  生面】+ **岛群 pass**【lattice 16 p0.15 独立盐 kSaltEndIsland，
  半径 5..12 顶 y 44..56，顶 2 层实心 + 下锥 2 层悬浮岛；air-only
  谓词自保 + **中央足迹护栏** bbox 触 |x|,|z|≤60 即弃 = 出口门 +
  入场平台区零岛【R2】+ 跨 chunk 走格外扩 s+rMax+2【R1 双 chunk
  恒等单测】】+ **chorus 岛顶装饰**【独立盐 kSaltEndChorus p0.6，
  cross stateless + chance_drops ≈ MC 0-2 果 + 0-1 株；生长不做
  = 主世界 only 生长 tick 后移 10c/10d 记偏离】+ **biomes_end 单
  群系池**【end_plains surface endstone no-op 覆写；MC 无群系偏
  离 + 10d 第二群系零核心缝；空池 init 点名】+ **end_stone_
  bricks**【hardness 1.25 MC / 2×2 配方 count 4 MC 精确 / stone 音
  族】+ **末影珍珠全链**【`throws_teleport` strict bool + throw/
  teleport_sound 配对【缺一 = 死字段点名】+ **one-right-click 8 面
  互斥**【food/drink/launcher/ignite/dye/bucket/shears/armor 全点名
  】+ material-only【tool 携旗点名】+ init 交叉检【双音 + wav 存
  在性】；挂点 = RMB 链潜行旋转后 placeBlock 前【MC 可交互块优先
  】；发射 = 眼位前 0.3 + **投掷者速度并入**【MC 1.9+】+ kPearl-
  LaunchSpeed 30 b/s【MC 1.5 b/t 绝对值——箭 1/4 比例 = 7.5 仅 3
  块弃】+ 冷却 60f 会话态【窗内再点 = 静默 no-op 吞点击实证】+
  creative 不消耗；Projectile 尾参 teleports【缺省 false = 箭/火
  球位级红线】+ stuck 复用零改动 → **pearlLanding**：catchUpDisk
  先行 + **2.5 球面均匀偏移**【particle counter 流 2 抽帧锁定】+
  hasRoomAt 上探 3【portal 先例】+ restorePosition fall 复锚【落地
  消坠伤】+ 落乘【MC 1.10】+ **无自伤**【零新 DamageSource/死因/
  字体，MC 5HP 偏离】+ probe 全败吞没不瞬移【封闭洞偏离】；mob
  扫掠跳过扩门【穿 mob MC 孪生】+ 0.625× 青色发光立方渲染【火球
  mesh 复用，stuck 即瞬移从不渲染】+ 2 wav 68→70【throw whoop
  320→980 Hz / teleport shimmer 1400→240 Hz】】；format 32 不变 /
  **sim 2 不 bump**【canary 4 EXACT——全 OW 无珍珠】/ 零 config /
  块 131→133 / atlas 170→172【[0..1,11] 零移位】/ item 99→101 /
  配方 112→113 / cutout 集 +1；2899/2899（+14 EndGen 10b ×8 /
  Pearl ×6）；结构免疫第 95 次【S1 ≡ base19 逐字节 ×2 + savenorm
  EXACT + 恰白名单 3 键——10b 内容 = 生成参考零 diff 最强形】；S2a
  去程臂【10a demo 复跑：activated + Traveled to end ×2 RAW + 逐字
  + 末地新内容雾内可见】+ S2b 珍珠臂【fresh 档热栏 16 珍珠 + f60
  RMB = `threw a 'ender_pearl'` + `pearl teleport to (1.395792,
  54.893940, -1.207714)` ×2 逐字恒等 + f70 RMB 冷却窗内 = 静默
  no-op 实证 + 截图 RAW 恒等 + 心行全满无自伤 + 热栏 16→15 crop】；
  S6 六面点名【biomes_end 缺失 / 群系 surface 未知块 / chorus_plant
  缺失 / pearl 缺一音 / wav 缺失 / endstone stateful 拒】；S2b
  canary 4 demo ×2 RAW + savenorm EXACT；性能 A/B 同档【旧 =
  d0c0435 v3.23.0 + g139 三形态锚：banner 实证 v3.23.0/v3.24.0 +
  PERF-WIN 三窗 upd med 0.575/0.585/0.594 vs 0.569/0.587/0.597 +
  render/swap 同档 + changesApplied 9/2/1 全逐位 + 终档 savenorm
  EXACT 零 format 最强形】；
  PITS 406【lattice 位切 int 截断负值 = 模运算先于 int 转换【半径
  -2..12 实测单测首跑全炸】+ JS 三元误写进 Python 生成器 + run 目
  录 stale assets 三连踩 = fail-fast 按预期工作】；详见
  `docs/archive/phase-3.24.0.md`）；
  门计数 213（**V3-10a 末地维度框架 + 真传送 v3.23.0** 门 213 全
  PASS【V3-10 相位 A/4，**项目第三维度** = 下界维度基建第二次消
  费，规模 ≈ V3-1 Phase B 门 194】：**入口 A-lite**【`end_portal_
  frame`（空）/`end_portal_frame_eyed`（嵌眼）= 双 stateless 块【项
  目无 per-state 纹理机制——单块 state_count 2 否决】+ 数据谓词
  end_frame/end_frame_eyed/end_portal strict bool 配对检 + `end_
  portal` 块【nether_portal 逐字镜像 light 11/destroyable false】+
  5×5 水平环纯函数族【ring/center cells + scan + 8 候选中心反解 +
  cellValid 孤儿谓词 + activation plan】+ `ender_eye` 物品【32×32
  独立 icon + 单盒 model，item 98→99】+ **嵌眼交互**【持眼右键
  frame：吞 1 眼 + 嵌眼态 + 环扫描；12 全 eyed + 中心 3×3 air →
  激活；frame 不可破坏 = 无去激活路记偏离】】+ **最小末地**【120×
  120 末地石台地 y[48,52] + 原点出口门 worldgen 常活【10d 前偏
  离】+ 虚空无地板 + 入场平台 5×5 obsidian @(40,52,0) **每次传送
  写入**【首访 end 段 journal diff = 恰 25 格，二次幂等——风险⑦
  实证；偏离 MC (100,49,0)】+ 落点 (40.5,53,0.5) 朝西 +π/2】+
  **传送新函数**【updateEndPortalEntry/travelEnd——travelPortal
  原文零触碰位级红线；1:1 独立原点无 8:1 / 返程 = 主世界出生点床
  校验【D8 三值化】/ 60f 倒计时 + 900f 冷却复用 / 声音复用
  portal_trigger/travel】+ **format 32**【dimension 词表**按 format
  分词**：30/31 携 "end" = version lie；≥32 三词 + end 段 {blocks,
  fluids,states} + end_entities 恒写 + endSeed 不落盘 + PITS 399
  四类降级点同 commit 盘点【strip 助手 ×5 扩 end 键 + gzip identity
  29→32 rebase】】+ **渲染 6 点**【暗紫黑 clear 0.05/0.03/0.06 +
  雾 8..48 + 日月星云雨 inOverworld 门 + F3 +end + ambience 第 5
  上下文 End=4 +ambience_end.wav 67→68 + **u_ambient/u_caveAmbient
  双 floor 0.25 按维度**【OW/nether 位级不变；set 点 = init + 翻维
  帧】】；块 127→131 / atlas 166→170（[10..13,10] 零移位）/ item
  98→99 / 声音 67→68；**门内捕获 ×2**【① shader 无光分支只读
  u_caveAmbient——单设 u_ambient = 末地全黑截图 ② 场景手术丘陵埋没
  = 7×7 挖深坑平顶】；2885/2885（+29 EndGen ×10 / EndPortal ×11 /
  SaveFormat32 ×6 + census re-pin 8 文件）；结构免疫第 94 次【S1 ≡
  base19 逐字节 ×2 + savenorm EXACT + 终档恰白名单 3 键 {format,
  end, end_entities}——末地惰性最强形】；S2 去程 = authored demo【7×
  7 坑场景 + 12×【瞄准+RMB】：12 嵌眼【4 次「no complete ring」= 环
  未全时正确语义】→ f100 `End portal activated at (3, 54, 3)` →
  f175 `Traveled to end at (40, 53, 0) from (3, 54, 3)` ×2 逐字恒等
  + 截图 RAW 恒等 + 末地场景视觉 + 热栏 13→1 眼 crop】+ 返程零输入
  臂【玩家站 worldgen 出口中心：`Traveled to overworld (end exit)
  at (0, 54, 0)` ×2 + 终档 pos 出生点精确 + end 段空】+ 末地持久化
  臂【end 段 = 恰 25 obsidian 平台格集合精确】；S6 五面点名【end
  stone 缺失 / 31 携 "end" 词 / 31 携 end 段 / 32 缺 end 段 / end
  stateful 缺 states 条目】；S2b canary 4 demo ×2 RAW + savenorm
  EXACT【sim 不 bump 实证】；性能 A/B 同档【旧 = bc26bed v3.22.0 +
  g139 三形态锚【STREAMING_OLD3/NEW3，PITS 387 第三演进】：banner
  实证 v3.22.0/v3.23.0 + PERF-WIN 三窗 upd med 0.327/0.323/0.324 vs
  0.533/0.573/0.575【旧树同二进制复跑 2× spread = 环境漂移带实证，
  新在带内 = 同档裁决】+ render/swap 同档 + changesApplied 9/3/1
  全逐位 + 终档 savenorm **恰白名单 3 键**【format 31→32 + end +
  end_entities——门 207「恰白名单 2 键」先例的 format bump 最强形】】；
  PITS 405【场景手术
  先探地形 + shader 无光分支双 floor + GCC-16 假阳性结构隔离 + 存
  档伪造只剥对应后键 + 场景派生同步 fluids】；详见
  `docs/archive/phase-3.23.0.md`）；
  门计数 212（**V3-14d strider 骑乘 v3.22.0** 门 212 全 PASS【V3-14
  相位 D/4，**全 4 相位收官**，项目首个骑乘面 = 新基建】：**rideable
  strict bool**【walks_on_lava 孪生解析；strider 首个/唯一骑乘物】+
  **Player m_carried 承载旁路**【setFlying 会话旗孪生：wish 锁 +
  moveInSubsteps/stepUp 旁路 + integrate no-op【比 fly 更锁：垂直键
  亦无效】+ fall 复锚每帧 = 落乘 1.05 落差永不坠伤；保留
  look/survival 计时器【落乘进熔岩会烧 = MC 语义】/swing 位移驱动】
  + **MobEntity m_ridden + riderSteer**【runAi 顶部纯新分支：WASD
  直控——数据 speed 沿航向 + kRideDecel 0.9 漂停【停帧 = release+38
  钉 0.9/0.81/0.729...】+ ambient 流契约保留【1800f = 13 hiss 钉】+
  **collidesWithEntities opt-out**【分离 pass 不顶坐骑——骑手盒设计
  性重叠，弹道虚门首消费于 mob】】+ **Game ride pass 单收口**
  【handleInteraction 后每帧；无骑乘 = 一次 null 检查 = 结构免疫根；
  落乘 6 条件：坐骑死/玩家死/飞行 toggle/面板开/坐骑入水 inFluid ∧
  ¬onLavaSurface【熔岩面保持骑乘 = MC 定案】/portal arm 帧 + 承载
  snap 背位 kRideCarryHeight 1.05【strider 身体盒顶，ride_height 不
  数据化 = YAGNI】+ steer 推送【玩家键愿 × 相机系 flatFwd/right】】+
  **tryRide**【RMB 链 tryBarter 后，tryMilk 范式：rideable 数据谓
  词，非 rideable = 穿透位级；已骑 = 本坐骑吞点击/异坐骑穿透；飞行
  拒骑吞点击】+ **Space/LeftControl 落乘**【Space 挂双击飞行窗记录
  之前 = 落乘 tap 不武装飞行 PITS 404④】；**承载 = 会话态零
  format**【31 不变——mob 不入档 = 骑乘关系无从持久，唯一自洽解非
  妥协；先例 = portal 冷却/飞行/羊毛实例态】；渲染零改动【相机/第
  三人称/站姿体 = 承载 snap 后自动】；MC 语义偏离 6 记档【无 saddle
  直骑 / WASD 直控无 fungus stick / 水伤下沉不做【落乘触发保留，
  下界无水 = 单测臂】/ 原地落乘 / 无脚步音族 / 站姿背位无坐姿
  pose】+ 落乘保留坐骑水平速度（漂移出口）；零 format / **sim 不
  bump**【canary 4 EXACT——全主世界无 strider 无骑乘路径】/ 零
  config / 零新 wav / 零新纹理；2856/2856（+9 RideParse ×2 /
  MobRide ×5【分离 opt-out/朝向速度/停帧 38/ambient 13 hiss/twin
  位级】/ PlayerCarried ×2）；结构免疫第 93 次【S1 ≡ base19 逐字节
  ×2 + savenorm EXACT——骑乘全链冷】；S2 骑乘臂 = authored demo
  【lava 沟场景 = 5 列贯通沟 x40 z34-38 挖 y32-52 + 桥 netherrack
  y31 ×4【顶 y32 骑行通道 + 玩家起点】+ glowstone 灯排 y38 ×5【脚格
  光 9 ≤ 15 spawn 门不变——灯位须对光门验算 PITS 404②】+ strider
  独占池变体 run 目录：f60 strider 生 (40.5,32,34.5)【(40,34) 唯一
  合法列——5-6m 环列 netherrack headroom 拒 + 桥列 headroom 拒】→
  f120 RMB = `rode the 'strider'`【kReach 4.09 界内，瞄准按体心
  atan2(−0.87,4.0) PITS 404③】→ f130 180° 转向【dx −1257px 单帧，
  mouseDelta 无钳制】→ f140-260 W hold 120f【strider +Z 2.0 块沿
  桥】→ f320 Space = `dismounted the 'strider'` + 1.05 落桥零伤；
  ×2 截图 RAW 恒等 + rode/dismounted 逐字恒等 + 第三人称骑乘视觉；
  **终态权威 = 截图 + DEBUG 行【demo save 红线不回写 PITS 403①】**】
  + 无输入臂 1800f ×2 RAW + savenorm EXACT 7/7【hp 20 桥面零 burn /
  沟 5/5 / 桥 4/4 / 灯 5/5 / fires []】；S6 点名【rideable "yes" →
  init rc 1】；S2b canary 4 demo ×2 RAW + savenorm EXACT；性能 A/B
  同档【旧 = 11c1840 v3.21.0 + g139：banner 实证 v3.21.0/v3.22.0 +
  PERF-WIN 三窗 upd med 0.589/0.762/0.702 vs 0.690/0.679/0.709 +
  render/swap 同档 + **changesApplied 9/3/1 全逐位** + 终档 savenorm
  EXACT【零 format = 最强形】】；PITS 404【git checkout 还原 = 未提交功能回退两连踩【v3.21
  piglin.json / v3.22 strider.json】+ 骑乘视线三件【沟/桥/灯】+ demo
  瞄准换算【体心 + 0.0025 px/rad + LMB 先打空】+ Space 双击窗绕过 +
  分离 opt-out 首消费】；详见 `docs/archive/phase-3.22.0.md`）；
  门计数 211（**V3-14c piglin 交易 v3.21.0** 门 211 全 PASS【V3-14
  相位 C/4，neutral 类叠加交易面】：**数据驱动 barter 面**【barter_
  input 单输入 gold_ingot【现行 MC 无三档表 = 立项假设证伪弃做】+
  barter_outputs 12 项加权表【MC 比例项目近似 Σ=249：gravel 80×8-16
  / nether_brick 40 / obsidian 40 / string 20×3-9 / leather 20×2-4 /
  soul_sand 10×2-8 / quartz 10×5-12 / ghast_membrane 10 / hoglin_
  meat 10 / water_bottle 6 / golden_apple 2 / netherite_scrap 1 头奖
  ；数量 [1,64]——drops 0 概率式拒收 = 付金无货非机制】+ 解析纪律 =
  milk 配对 + wool_weights 字段族 + drops 两形式互斥】+ **checkBarter
  纯函数**【checkWoolDrops 范式：input/output 存在 + countMax ≤
  maxStack，首个失败 mob 点名，S6 实机 rc 1 直证】+ **tryBarter**
  【tryMilk 范式挂点 tryDyeMob 后：targetMob kReach + 数据谓词；错
  手持 = 吞点击 failed-milk 规则；非 barter mob = 穿透位级】+
  **barterItem() 无状态 roll**【rollBarterOutput 单 uniform01 累计
  权重 + rollDropCount 单 nextMix，固定数量零流消耗，非 barter mob
  零流红线】+ **不激怒 = 结构性质**【激怒单收口 damage()，barter
  路径零调用——挤奶先例同款，无豁免字段】+ **产出走地面
  ItemEntity + V2-6 磁力**【MC 抛出孪生非直接入包】+ **barter.wav**
  【0x6A11 定种双音 chime 880→1318.5 Hz，66→67 幂等既有 66 件字节
  恒等】；即时交易（MC 6s 检视 = 记档偏离）；零 format 31 不变 /
  **sim 不 bump**【canary 4 EXACT】/ 零 config / 零新纹理【物品图标
  全既有，atlas 166 不动】；2847/2847（+14 BarterCheck ×6 / 解析 ×4 /
  roll 纯函数 ×1 / MobBarter ×2 / SoundBarter ×1 + FNV 重钉）；结构
  免疫第 92 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——barter 活
  在 wasPressed(Right) 下全冷】；S2 交易臂 = **authored demo**【猪灵
  独占池变体 run 目录 + 1×3 视线沟【1×1 洞被 rim 遮挡不可见 = 射线
  几何 PITS 403④】+ 12 拒生沟【scan 序钉生成 cell】+ 临时插桩校准
  准星至 kReach 界内【眼-体心 5.0 恰界，feet 距 5.54 = MISS 假象】：
  f60 猪灵生沟 (40.5,51,34.5) → f120 RMB = `bartered with 'piglin'
  (gold_ingot -> obsidian x1)` ×2 逐字恒等【帧锁定 roll】+ 终帧截图
  RAW 恒等 + 热栏 crop 目检 gold 3→2 + 心满 HP 20 不激怒】+ 无输入
  臂 1800f ×2 RAW + savenorm EXACT 6/6；S6 点名【temp 假 output →
  init rc 1】；S2b canary 4 demo ×2 RAW + EXACT；性能 A/B 同档【旧 =
  113ed11 v3.20.0 + g139：banner 实证 v3.20.0/v3.21.0 + PERF-WIN 三窗
  upd med 0.561/0.584/0.571 vs 0.552/0.567/0.567 + render/swap 同档 +
  changesApplied 9/3-2/1【win2 = streaming 边界 real-dt 域】+ 终档
  savenorm EXACT【零 format = 最强形】】；
  PITS 403【demo 观察红线 = 无退出写 + run 目录 stale assets 两连探
  踩坑 + kReach 边界瞄准按体心 + 生成环视线几何 + ambient 每帧耗流
  = roll 断言必 authored demo】；详见
  `docs/archive/phase-3.21.0.md`）；
  门计数 210（**V3-14b ghast v3.20.0** 门 210 全 PASS【V3-14
  相位 B/4，下界首个爆炸射手】：**flyShoot 分支**【runAi 飞行
  dispatch 内 flying ∧ shootRange>0 数据门——bat shootRange 0 走
  flyCruise 原文位级红线：seesPlayer【alive + detect + kDetect
  Vertical 2.0 + shootRange】→ hover 保持（水平速度归零）+ 面向
  + 4.0s 冷却发射；否则 bat cruise 原文】+ **explode_radius /
  shoot_sound 数据属性**【strict 非负 >0 须 shoot_range；ammo 规则
  豁免爆炸射手（火球撞击即消耗永不钉住）；shoot_sound 默认 "shoot"
  位级 + ghast "ghast_roar" 发射前咆哮 + init wav 交叉检
  ambient_sound 孪生】+ **火球 = Projectile 复用**【damage 0 /
  hurtPlayer / explodeSource="ghast" 尾参缺省 0 = 旧调用位级；爆炸
  三接线 = stuck→explodeAt+kill 钉住即爆 / 玩家接触→explodeAt /
  mob 扫描跳过爆炸弹（火球穿 mob MC 孪生）】+ **渲染 = 单色发光
  立方**【0.4，1.0/0.55/0.15 无旋转，drawArrows 分支 + 惰性 mesh】
  + 内容族【ghast 1.5×1.75 五盒 / ghast.png 16×16 atlas [9,10]
  165→166【物品图标 = 独立 32×32 RGBA 透明底 PNG 非 atlas tile】/
  声音 2 件 64→66【ghast 嘶鸣 0x6600 1.4s / ghast_roar 0x6E0B
  0.5s】/ 池 +ghast 2 总 33 尾追加位级 / membrane 物品 0-1 掉
  xp 5】；**门内捕获 = V3-14a 字体码点笔误修复**【「第二爆炸字」
  = 爽 U+723D 非 炸 U+70B8——charset/表/PNG/单测四一致地错，
  门 210 死因屏 crop 首渲染显「爆?杀死」；修复 = charset 换入 +
  九 glyph 重格 +1（0x70B9..0x7206）+ top-512 红线 131072 px 恒等
  + font.png FNV 重钉 + test_font cell 锚重钉 = 一致性 pin 抓不
  到语义错的实证 PITS 402④】；零 format 31 不变 / **sim 不
  bump**【canary 4 EXACT】/ 无击退 + 破碎无掉落 + 点火 100%（V3-
  14a 继承）+ 火球 = 箭弹道（近程弧线补偿朝上 MC 偏离）+ 射手自
  伤（MC 免疫自身火球偏离）记档；2833/2833（+12 MobRegistry 爆
  炸面 ×5 / MobFlyShoot ×4 / SoundGhast ×2 / GhastDataPinned）；
  结构免疫第 91 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——字体
  重格后复验，锚场景无 9 个移位 glyph 消费方 = 免重锚】；S2 下界
  决定性场景 v5【player nether 高原 (40.5,53,40.5) pitch 0 +
  obsidian 平台 4【br 3 负对照】+ 环清 y50-52 三带【floor top
  出 kSpawnFloorDelta 2 带 = 地面 pick 全败 cap 永不饱和】+
  obsidian 顶盖 y57-121【in-air 顶向下扫描压 feet 55 =
  kDetectVertical 2.0 恰线】+ netherrack 架 4 y56【br 0 正对照】：
  1800f ×2 截图 RAW + savenorm EXACT + 终档 9/9——架 4/4 破【玩
  家接触爆破，爆点 = 火球盒底位 PITS 402③】/ 平台 + 顶盖全存【br
  3 = r 3 恰界】/ 玩家 4 接触死 deathCount 1 / fires [] /
  nether_entities []【mob 不入档 = format 30 设计 PITS 402②】；
  决定性时间线 f240 生 + 4s 冷却发射 + 顶盖卡壳自爆自伤 5 +
  f870/f1110 同确定性 cell 新生 = 非重生【死亡反证法 = XP orb
  缺席】】；S2 视觉【492f 火球发光立方 + ghast 五盒同框 + 死因屏
  「被 ghast 的爆炸杀死」全行正确 = 字体修复 E2E 实证】；S6 点名
  【shoot_sound 缺 wav → init rc 1】；S2b canary 4 demo ×2 RAW +
  savenorm EXACT【headless 必 --frames > demo total，无 --frames
  = finished panel 观察循环永等 + timeout autosave 假 EXACT 陷阱
  PITS 402⑤】；性能 A/B 同档【旧 = e1320b4 v3.19.0 + g139：banner
  实证 v3.19.0/v3.20.0 + PERF-WIN 三窗 upd med 0.578/0.604/0.640
  vs 0.549/0.530/0.557 + render/swap 同档 + changesApplied 9/2-3/1
  【win2 = streaming 边界 real-dt 域】+ 终档 savenorm EXACT【零
  format = 最强形】】；PITS 402【下界决定性场
  景三件 + mob 不入档同位「重生」假说 + 爆点盒底位口径 + 字体
  码点笔误语义门 + canary --frames 纪律 + bob 恰线闪烁】；详见
  `docs/archive/phase-3.20.0.md`）；
  门计数 209（**V3-14a 爆炸机制 v3.19.0** 门 209 全 PASS【V3-14
  相位 A/4，ghast 前置机制族】：**纯核心 world/explosion**【scanExplosion
  = 包围盒确定 x/y/z 序扫描 + 格中心距离 + broken = destroyable ∧
  blast_resistance < 局域强度(radius−dist) + ignited = flamable 未破
  【break 优先】/ explosionDamage = ceil((1−dist/r)×12) 整读 界 0】+
  **块属性 blast_resistance**【strict 非负 absent 0.0；obsidian = 3
  数据存活 radius-3 blast 全域】+ **Game::explodeAt**【setBlock 收口 +
  碎片 spawnBreak 种子契约 + 中心 spawnFire + boom 音 64 + 玩家/mob
  衰减伤害【创造门自动免疫】】+ **--explode x y z [r] CLI seam**【帧 0
  应用 --weather 孪生 + 严格有限数 + r 缺省 3 + 管理旗/demo 三重互
  斥；游戏内暂无消费方 = V3-14b ghast 火球首个真触发】+ 死因「死于爆
  炸/被 <name> 的爆炸杀死」【字体 +2 爆/炸 428→430 扩展区 re-cell +2
  top-512 位级 test_font 全锚重钉】；无击退（项目无击退面 V3-15 先
  例）/ 破碎无掉落 / 流体不触碰 / 点火 100% 确定（creeper 25% roll
  偏离）记档；零 format 31 不变 / **sim 不 bump**（canary 4 demo EXACT
  实证——seam 无 demo 形）；2821/2821（+10 ExplosionTest ×5 /
  BlastResistance ×4 / SoundExplosionTest ×1 + 死因 2 断言）；结构免
  疫第 89 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——无 seam 无
  blast 全冷】；S2 密封石室双臂【场景 = fresh 60f 去火 + 14×14×7 石
  室封死火域 + 玩家口袋（PITS 401①③）：a1 = health 18【dist 2.5 →
  dmg 2 衰减整读】+ (1,56,0)/(2,56,0) 破【journal 回生成态条目消失
  PITS 401②】+ **(3,56,0) 恰界上存活**【local 0 硬界 pin】+ (5,56,5)
  房外对照 + entities=0 无掉落 / a2 = obsidian 柱 (2,56,0)/(2,57,0)
  双存活 vs 邻格破 = blast_resistance 数据对照；双臂截图 ×2 RAW +
  savenorm EXACT×2【fires[] 地下生成火簇 real-dt 域】】；S2b canary 4
  demo ×2 RAW + EXACT；S6 点名【init 负 blast_resistance → rc 1】；性
  能 A/B 同档【旧 = b71cb5e v3.18.0 + g139 banner 实证：PERF-WIN 三窗
  upd med 0.393/0.550/0.593 vs 0.571/0.549/0.588 + render/swap 同档 +
  changesApplied 9/3-2/1【win2 = streaming 边界 real-dt 域】+ **终档
  savenorm EXACT**【零 format = 最强形】】；PITS 401【爆炸门场景三纪
  律：石室封火域 + journal 回生成态消失断言法 + 地下火簇 savenorm
  域】；详见 `docs/archive/phase-3.19.0.md`）；
  门计数 208（**V3-11b 创造物品栏 v3.18.0** 门 208 全 PASS【矩阵 ⬜
  项小→大推进 4/6，**V3-11 创造模式全项完成**】：E 面板创造双
  tab【标题行「物品栏/背包」按钮，激活橙框；背包 tab = 既有 E 内容
  位级；生存 E 面板零变化 = a7 臂旧≡新二进制截图字节恒等】+
  **前缀搜索**【项目首个打字面：SDL_StartTextInput 仅创造 Inventory
  面板期开【SDL3 默认关 = 结构性免疫根】；Input 帧态 frameText/
  frameBackspace【wheelDelta 孪生 frameBegin 重置 256 raw 界】；
  词表 [a-z0-9_] 小写归一 + 24 上限 + 光标帧锁定闪烁；不入 tap 词
  表 = demo 录制 schema 8 型不变】+ 224 物品 name 升序过滤 + 6×4
  网格滚轮翻页【1 tick = 1 项双向夹紧；缩表重夹】+ **左键满组/右键
  单个授予选中热栏位**【同物合并清耐久附魔 / 异物替换 / 满同物
  no-op / pickup 音】+ **搜索焦点数字语义**【tab 开时数字 = 文本不
  切热栏 = 门内 xdotool 双投递实证定案】+ demo author 面扩展
  【timeline mouse_move 可选 x/y 绝对位【文件 schema 既有，4 canary
  位级恒等】+ 键词表 +g + Python 镜像同步】；零 format 31 不变 /
  零 config 键 / **sim 不 bump**【canary 4 demo EXACT 实证】；2811/
  2811（+10 CreativeLayout ×2 / CreativeTabUI ×6 / Input frame ×2）；
  结构免疫第 88 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——文本
  输入默认关 + 面板未开零键差零像素】；S2 面板臂【全 headless
  demo，捕获点击先行 = PITS 400①：a0 vs a1 = 55 360 px 面板在 / a1
  vs a3 = tab 视图 + tab 行 107 px / a2 授予臂 fresh + 退出写 =
  存档 slot0 = allium×64 + 背包视图 slot0 渲染 / a7 生存 E 旧≡新
  字节恒等 / 全臂截图 + 存档 ×2 RAW】；**S2c v3.17.0 补证臂**【门
  207 空转断言真 E2E：a4b = fresh + 捕获 + G + 低头 + 单帧 LMB →
  退出写档 creative=True / (0,53,0)=air 即挖 / entities=0 无掉落 /
  pos 飞行不坠 + a5 生存对照未破】；**S2d 搜索 xdotool 臂 ×2**【项
  目首个文本输入 E2E：捕获 + G + 2【开面板前选槽】+ E + 打字
  "app" + cell0 点击 → 退出写档 slot1 = apple×64 + 退出截图 cell0 =
  苹果图标 + 调试日志 frameText 逐字符送达】；S2b canary 4 demo ×2
  RAW + savenorm EXACT；S6 无【零新解析面】；性能 A/B 同档【旧 =
  57c417e v3.17.0 + g139 vs 新 + g139 banner 实证：PERF-WIN 三窗 upd
  med 0.635/0.624/0.753 vs 0.712/0.586/0.605 + render/swap 同档【新
  侧 win2 swap max 208 ms = 一次性 OS 停顿】+ fluid·fires·spread·
  ents·stream 同档 + changesApplied 9/3/1 逐位 + **终档 savenorm
  EXACT**【零 format = 最强形——面板/文本输入无输入全冷路径结构性零
  成本】】；PITS 400【demo 无初始指针锁定【门 207 G/即挖断言空转复
  盘】+ save-spec 红线禁 F5 + xdotool 数字双投递 + X grab 阻塞外来
  屏捕 + 门机窗口 679×744 口径】；详见
  `docs/archive/phase-3.18.0.md`）；
  门计数 207（**V3-11a 创造基础 v3.17.0** 门 207 全 PASS【矩阵 ⬜
  项小→大推进 3/6】：**G 切换**【GameKey::G 插 FlyToggle 前 kKeyCount
  尾钉不动；locked pointer + 仅存活 = C 键范式】+ **创造 = 存档
  flag**【format 31 player.creative strict bool 恒写【dimension 先例】
  pre-31 迁 false / 30 携键 = version lie 点名 / 非 bool 点名】+ **不
  死**【damage 单收口 creative 门 = 全源免疫】+ **饥饿静态满**【入场
  填饱 + 衰减/饥饿 tick if(!m_creative) 包裹非 early return 保护 lava
  段】+ **即挖**【duration 0 复用 data-driven instant path】+ **无
  掉落/无 XP/无挖掘耐久**【breakBlock gate 只包 4 段，粒子音效保留；
  声明前移重构】+ **放置 3 点免消耗** + **开关 = setFlying**；**sim
  不 bump**【canary 4 demo 回放 EXACT 实证 = 存档态增量功能 survival
  路径位级不变】；2801/2801（+6 SaveFormat31Test ×3 / PlayerTest.
  Creative ×3【对照臂 23 tick 裕量 = 1/60 双累加边界纪律】）；结构免
  疫第 87 次【S1 ≡ base19 逐字节 ×2 + savenorm EXACT——creative 默认
  off 零键差零像素】；S2 creative demo 臂【场景 60f fresh 去火 +
  format 31 creative true；截图 ×2 RAW；⚠ 门 208 复盘：F5 被
  save-spec 红线禁用 + demo 无初始指针锁定 = 即挖/无掉落断言空转
  【PITS 400①②，补证 = 门 208 S2c a4b 臂】】；S2b canary 4 demo ×2 RAW + savenorm
  EXACT；S6 点名【实机 format-30 携 creative → rc 1 + 单元 ThreeWay
  三面】；性能 A/B 同档【旧 = 6b031c5 v3.16.0 + g139 banner 实证：
  PERF-WIN 三窗 upd med 0.578/0.667/0.650 vs 0.690/0.596/0.652 +
  render/swap 同档 + changesApplied 9/2-3/1【win2 = streaming 边界
  real-dt 域 v3.14.0 先例】+ **终档 = 恰白名单 2 键**【format 30→31 +
  player.creative missing-in-old，v3.4.0 format 跳变「恰白名单 4
  键」同款】——creative 无输入全冷路径结构性零成本】；PITS 399【format
  bump 测试面 = 4 类降级点盘点【首跑 61 失败全此族】+ demo save-spec
  结果捕获 F5】；详见 `docs/archive/phase-3.17.0.md`）；
  门计数 206（**V3-15 生存/表现小批 v3.16.0** 门 206 全 PASS【矩阵 ⬜
  项小→大推进 2/6】：**netherite 火·熔岩免疫**【物品 fire_resistant
  strict bool armor-only = parseArmor 守卫 shears 孪生 + 4 件护甲 true；
  setArmorSlot ANY 派生；三抑制 = 熔岩 tick 不落地 accumulator 重置 /
  接触不点燃 Phase-57 门控 / 火效果 tick 抑制视觉保留；**熔岩死因覆
  写**（fire 效果致死 ∧ inLava → 「死于熔岩」= MC 元素归因，门内实证
  首版报「死于燃烧」）；击退抗性弃做 = 无玩家击退面无消费方记档】+
  **portal UV 动画**【纹理水平 2 周期重写 x%8 左半 ≡ 右半其余 164 张
  位级不变；basic.frag tile-rect 分支 u_portalAnim 门控 + phase =
  m_frameCount % 120 纯函数，tiled/legacy 双路径统一 sampleUv，off =
  位级 pre-v3.16.0；init atlas 缺 tile fail-fast】+ **蒸汽粒子**
  【updatePortalSteam 每 6 帧 8×8×9 盒【y 非对称 feet-4..+5 = 门内首
  版 y+3 漏顶行场景捕获】1/10 确定性 roll fire 种子契约专属盐；
  spawnSteam = portal 纹理 0.12 半透立方体 blend pass -0.4 m/s² 慢升
  0.8-1.4 s；portal.steam 门控 off = 零发射】；2795/2795（+3
  FireResistantArmorField/SteamIsDeterministicAndRises/
  NetheriteArmorSuppressesLavaBurn）；结构免疫第 86 次【S1 ≡ base19
  逐字节 ×2 终态树复核】；S2a portal 场景【存档 ×2 RAW 恒等无火域 +
  动画关控制臂 ×2 RAW + 单跑目检漩涡流动/蒸汽 + f400/f460 diff 3560
  px；**动画内容截图 ×2 恒等非有效断言** = 退出帧 off-by-one × 高频
  纹理 PITS 398③】；S2b 熔岩池双臂【免疫 health 20 ×2 存档 RAW /
  对照 health 0 ×2 + 「死于熔岩」目检 = real-dt 场景域 health 断言权
  威】；性能 A/B 同档【旧 = 55da85d + g139：PERF-WIN 三窗同档 +
  changesApplied 9/3/1 逐位 + 终档 savenorm EXACT——三功能无输入全
  惰性结构性零成本】；PITS 398【场景 fresh 档自带 worldgen 地下火
  去火纪律 + 存档手术格式 fluids/armor/池格 + 动画内容门协议 + MC_LOG
  单参】；详见 `docs/archive/phase-3.16.0.md`）；
  门计数 205（**V3-13 死亡统计屏 v3.15.0** 门 205 全 PASS【矩阵 ⬜
  项小→大推进 1/5，用户 11-06 目标定案】：死亡屏 2 行 → 统计屏 =
  「你死了！」+ **致死原因行**【`Player::damage` DamageInfo 重载，2 参
  旧签名保留委托 None = pre-V3-13 位级；仅致死一击来源：Fall 死于高
  处掉落 / Void 死于世界之外 / Starve 饿死 / Lava 死于熔岩 / Drown 死
  于落水 / Arrow 被箭射死 / Mob「被 <name> 杀死」init-capture / Effect
  死于燃烧·毒·药水——9 措辞全字体表内 = 字体 418→428 +1 字形「于」
  【CJK_CHARSET 代码点序插入 + 重跑生成器：TTF pin / legacy 33 位级 /
  top-512 红线恒等 / 扩展区重排格 0x4E8E 后 +1 / atlas 256×2112 尺寸
  不变 / snippet 手贴 font.hpp；test_font 4 锚重钉含 vector 末元素无
  尾逗号正则必漏】+ 固定物理偏移行距【fScale 仅 font_scale 不含
  ui.scale = PITS 397，首版 8 行叠一行门内捕获】+ **会话统计 5 行**
  【采挖/放置/击杀 = Game::SessionStats（breakBlock 单收口 /
  placeBlock 双 setBlock 含 slab 合并 / 玩家致死近战 + 箭——与 SURV-7
  持久 kill.<name> 全部死因语义不同记档）+ 行走 = Player 水平位移
  累计传送阈值守卫 + 存活 = 帧锁定 m_frameCount/60；不存档 = 记档偏
  离 MC scoreboard 持久】；**Game Over 屏 = 死亡屏本身**（无 hardcore
  = 记档偏离）；2792/2792（+5）；结构免疫第 85 次【S1 ≡ base19 逐字
  节 + 字体重排格零像素复核——无输入无 CJK 渲染】；S2 场景手术 24 格
  竖井坠落死亡臂【无输入 ×2 RAW + savenorm EXACT（fall 帧锁定死亡帧
  确定）+ 死亡屏裁剪目检全行】；S6 无（零新解析面）；性能 A/B 同档
  【旧 = d61a757 v3.14.0 + g139：PERF-WIN 三窗同档 + changesApplied
  9/3/1 逐位 + 终档 savenorm EXACT】；详见
  `docs/archive/phase-3.15.0.md`）；
  门计数 204（**V3-8b 手柄习惯映射定案 v3.14.0** 门 204 全 PASS：
  用户 11-06 三项定案【调研先：SDL3 手柄数据库归一化 Xbox/PS/Switch
  三大布局到同一逻辑位 = 单表覆盖无需多表，山湾克隆 = 数据库已识别
  V3-8a 实机铁证】：**L3 = 蹲伏**【补键盘 LeftControl 手柄缺口 MC
  Java 惯例】/ **RT 扳机 = 疾跑**【0.2 死区数字化按住 = Shift 左摇
  杆同款，B 解放】/ **B = 飞行 toggle 专用钮**【新 GameKey::FlyToggle
  仅手柄键 = mapKey 永不返回 256 键黑盒钉，单击 setFlying(!) 无双击
  窗，键盘双击 Space 不变 A 双击冗余记偏离】；config 全自定义 = 定案
  不做；LT/R3/GUIDE/Dpad 上下左保持未映射记档；**首个实际 sim bump
  1 → 2**【录制的 gamepad 事件按当前解释重放 = v3.13.0「输入路由」
  条款首实例；4 canary 重新 author；门内捕获 Python 镜像常量 SIM_
  VERSION 漏 bump = 金丝雀先于用户发现 PITS 396①】；2787/2787（+3
  RTTriggerSprintDigitize/L3CrouchHold/FlyToggleKeyIsGamepadOnly +
  TriggersUnmapped re-pin）；结构免疫第 84 次【S1 ≡ base19 committed
  config 口径逐字节 + savenorm EXACT——手柄映射 = 无手柄冷路径】；S2
  sim-2 canary 4 demo ×2 RAW + savenorm EXACT；**S2b 首个 bump 实证**
  【sim-1 旧 canary rc 1 点名 + --demo-force rc 0 WARN + force 终档
  savenorm ≡ sim-2 canary = 纯键鼠录制行为恒等最强形】；性能 A/B 同
  档【900f 无输入 PERF-WIN 三窗同档 + changesApplied 9/2/1 vs 9/3/1
  real-dt 域 + 终档 savenorm EXACT】；**实机手感验收归用户**【门强度
  记档同款 V3-8】；详见 `docs/archive/phase-3.14.0.md`）；
  门计数 203（**demo 独立 sim 版本 v3.13.0** 门 203 全 PASS：用户
  报障 `--demo example.dmo` 被拒"recorded with v3.11.0, this is
  v3.12.0 - incompatible"【旧设计 = 构建版本串当模拟语义代理，纯渲染
  版误杀全部 demo】；**定案 = 独立 sim 版本** `kDemoSimVersion = 1`
  【bump 纪律：仅帧锁定模拟语义变更（update/物理/AI/流体/生成/输入
  路由/demo pacing）才 +1，纯渲染/UI/音频/内容/文档不 bump = v3.12.0
  阴影缩尺不 bump 实例】+ `recorded_with` 构建串仅信息展示永不拒播
  + **legacy `version` 指纹零迁移映射 sim 1**【用户手头 .dmo 全部继续
  可放】+ 混用 schema 点名拒 + sim 不匹配 rc 1 点名 + `--demo-force`
  逃生门【仅 bypass sim 门 schema 严格性保留 WARN 点名 / 无 --demo
  带 force rc 2】；**canary 纪律**【4 shipped demo = 模拟语义金丝雀
  每版门内回放 savenorm EXACT，破坏 = bump + 重新 author】；2784/
  2784（= 2777 + V3-8a 手柄 1【d5a5ea6 并行提交】+ 本版 6）；结构免疫
  第 83 次【S1 ≡ base19 committed config 口径逐
  字节 + 用户 ui.scale 2.0 口径 ×2 自洽——锚假失败 = 用户 config 调
  值 PITS 394】；S2 四 demo ×2 RAW + savenorm EXACT + **S2b 用户报
  障场景实证**【git 4531c42 旧 example.dmo legacy 回放成功 + 终档 ≡
  现行 schema 回放 = 映射行为恒等】；S2c sim-2 拒 + force 旁路；S6
  force 无 --demo rc 2；性能 A/B 同档【changesApplied 逐位 + 终档
  savenorm EXACT】；详见 `docs/archive/phase-3.13.0.md`）；
  门计数 201（**V3-9 demo 回放 v3.11.0** 门 201 全 PASS【**3.x
  矩阵收官**】：注入内核 = Input handle* 收口【与 xdotool 同款路径】
  + **双 Input 路由**【回放 = 观众 Input 为 SDL 单消费者 + 玩家通道
  零 pump 纯注入 = 改世界操作观众通道无消费者 结构性零遗漏】+ 编写
  /录制/回放三 CLI 旗互斥 + demo 文件 = V3-7 gzip 容器严格 schema
  【version 指纹拒播 / 乱序 / 未知 type 带 8 词表 / world 双键 /
  gzip 损坏】+ 0.5× = render-only 保持【帧锁定不双推】+ --frames 按
  模拟帧计【任意倍率同终态】+ 观众 orbit render-only【aimForward 不
  偷 demo 瞄准】+ save 引用槽永不回写观察红线 + shipped 示例 demo
  285 B 幂等；2777/2777（+43）；结构免疫第 81 次【S1 ≡ base19 +
  EXACT】；S2 六臂【回放 ×2 首放固化 / 录制→回放闭环 2810 B / 编写
  臂位移 4.121 / 观众路由姿态恒等 / 变速双向 EXACT+76px 角标 / 结束
  面板 lum 32.0】；S6 7 面点名；性能 A/B 同档【回放自成本 sub-ms】；
  **门内捕获修复 demo UI 绘制序缺陷**【块在主批 flush 后 = 顶点不
  消费 + 截图 = back buffer 落后一帧既有语义 → 独立批 + headless
  双渲染 + badge 移时钟下】；8 偏离；详见
  `docs/archive/phase-3.11.0.md`）；
  门计数 200（**V3-6 世界边缘雾 v3.10.0** 门 200 全 PASS【**base19
  重锚首重锚 225272 B**】：编排者实证定案【无输入 worker = 16 列后
  零扩展 PIPE-1 纪律 → 锚图"浮空截面" = 演示区边界 32-45 块 < 雾
  start 750 完全可见；fog off ≡ on 实证可见世界全 <750；现有雾按
  目标盘算对未填充盘缘无效】→ **fog end = min(静态 end, 实际填充盘
  cheb 半径 ×16)**【filledChebyshevRadius 填充 rim 语义下闭保守 +
  fillClampedEnd/fogFilledRange 纯函数 + render 雾块列快照共享零新
  树走查 + 下界同款 clamp【首传 3×3 半径 1 = end 16】；稳态盘满 64
  → min(1000,1024) = 1000 位级恒等【65 滞回变体钉】；零配置新键/零
  format/零新 worker 活动】；2734/2734（+10）；重锚论证【diff 20940
  px 全盘缘带 + 前景/HUD 0 diff + 单调趋天空 0 违例 + 单雾因子 100%
  ≤2LSB + 留证五图 + 存档 savenorm vs 旧侧 EXACT】；S1 ≡ base19 ×2；
  S2 fog-off ≡ base18 逐字节【三方闭环 = 唯一像素面】；性能 A/B 同
  档【16 列扫描零成本 + 逐位 + 终档 EXACT】；详见
  `docs/archive/phase-3.10.0.md`）；
  门计数 199（**V3-5 建筑内容族 v3.9.0** 门 199 全 PASS：**核心仅
  worldgen 4 文件**【Sediment 解析 absent=disabled 位级 legacy +
  [0,1] 严格 + pass 生成链最后读最终湖底 + 3 纯谓词 + fail-fast】：
  20 块【clay drops 4×clay_ball / mossy_cobblestone / bricks +smelt
  terracotta / stone_bricks / mossy_stone_bricks / **terracotta 15 色
  染色族**【项目染料词表含 white 无 lime = 设计 16 收敛偏离 1】】+ 2
  物品 + 17 配方 + 纹理 20【染色混合公式 (base×3+dye×2)//5 自建偏离
  4】+ atlas 145→165 空格零移位 + **水底 sediment pass**【worldgen.
  json 数据驱动 0.06/0.008，per-column 纯函数双盐，dry 列零触碰，
  熔岩湖双谓词拒，clay 优先顶 1 层；发行 census 1024² eligible 3683/
  clay 211/mossy 26 沙漠沙洋底 only】；2724/2724（+27 含发行世界
  census 样本列 ground truth）；结构免疫第 80 次【S1 ≡ 锚 +
  savenorm **EXACT** + 白名单 4 键】；S2 三臂【密封水室展示行 ×2 RAW
  【6 纹理水下可见 + 池格 32 精确】/ **破 clay → 4× clay_ball**【磁力
  + 编辑回退】/ 熔炼 → brick【fuel 4201 验算】】；S6 4/4【概率越界
  ×2 / 字符串 / 染色族缺一色点名】；性能 A/B 同档【upd 均值 0.554 vs
  0.598 噪声带 + 逐位 + 终档 EXACT】；详见
  `docs/archive/phase-3.9.0.md`）；
  门计数 198（**V3-3 下界 mob v3.8.0** 门 198 全 PASS：**5 mob 纯
  数据**【zombified_piglin hostile 孪生 zombie undead false / piglin·
  hoglin **neutral 新类**【damage() 单收口任意来源激怒 + 30 s real-dt
  脱激 + chase 谓词第二支 (neutral ? m_angry : true) 位级根】/ magma_
  cube 不分裂不跳 blob / **strider passive + walks_on_lava**【点火豁免
  【火块仍点燃】+ 熔岩面 feet-on-plane walk 档 snap 不动点 + 生成面
  熔岩源顶面】】+ **下界生成池零新基建**【m_nether.mobs 预留槽 +
  loadNetherSpawnPool fail-fast + 共享类型表 + 策略继承 + 只 tick 活跃
  维既有】+ **strider 光门 7→15**【熔岩自发光 15 机制缺口门内实证】
  + 食物链 hoglin_meat +4/熟 +8 + 地面 ambient 3 件【runAi 数据门控
  分支】+ 纹理 9【atlas 145 空格零移位】；2697/2697（+39）；结构免疫
  第 79 次【S1 ≡ 锚 + EXACT + 白名单 4 键】；S2 三臂【下界生成流 ×2
  恒等 + 截图 RAW / **strider f660 @ y=32.0 熔岩海顶面精确 ×2 + 540f
  零 burn**【环全清 cap 永不饱和 = 决定性臂】/ 池隔离 OW 4 + 下界 0】；
  S6 6/6 点名【互斥/双旗非 bool/池缺失/池未知 mob/ambient 单向对】；
  性能 A/B 同档【changesApplied 逐位 + 终档 savenorm EXACT】；7 偏离；
  详见 `docs/archive/phase-3.8.0.md`）；
  门计数 197（**V3-2 Part 2 下界深化 v3.7.0** 门 197 全 PASS：**全
  nether-scoped overworld 位级不变**【ambience 30 组输入面单测 + S1 锚
  双保险】零渲染/零 format/零 config：T1 水蒸发【下界泼水桶 = 桶变空
  桶 + evaporate 音 + 日志，零格触碰点击恒消耗；熔岩桶正常放置】+
  T2 音效族 11 件【nether/nylium/stem 3 族 9 + evaporate + ambience_
  nether，49→60 幂等；13 下界块 sound_material 重指派全钉】+ T3 magma
  light 3 + T4 ambience 第 4 上下文【nether > cave > day/night 默认参
  inNether=false 位级】+ T5 soul sand walk_speed_factor 0.4【严格
  (0,1] 解析 + 双 feet 格取最小 + 仅步行疾跑含 MC 同款 + ×1.0f 位级
  恒等】；2658/2658（+18）；结构免疫第 78 次【S1 ≡ 锚 + EXACT + 白名
  单 4 键】；S2 三臂【下界 shot ×2 RAW + ambience_nether 事件 a=2 b=2
  逐一对 / **步行比值 0.403**（3.0 s W-hold dx 4.321 vs 10.712）/ 桶
  蒸发 + OW 对照水正常放置】；S6 3/3 点名【1.5/0/"0.4" 字符串】；性能
  A/B 同档【均值 0.568 vs 0.557 + changesApplied 逐位 + 终档 savenorm
  EXACT】；详见 `docs/archive/phase-3.7.0.md`）；
  门计数 196（**V3-4 netherite 材料链 v3.6.0** 门 196 全 PASS：
  **零核心代码纯数据**【git status src/ = 空——"加材料 = 数据"第四档
  验证】：ancient_debris 块 +smeltable_to netherite_scrap（CRAFT-6 块
  物品继承）+ ingot = shapeless 4 scrap + 4 gold_ingot【偏离 1：MC 用
  nugget】+ 工具 3【dur **2031** MC 精确 / bp 4.0 项目铁刻度 / ad
  4·5·4.5 / ea 14 / **fast_against 2.0 × 21 块**【铁石族 10 + nether
  台地 11】/ repair ingot / 直接 crafting【偏离 2：项目无钻石工具】】+
  护甲 4【dur **545/792/743/644** = 钻石 ×1.5 MC 精确 / ap 3/8/6/3 /
  ea 10 / **shapeless 升级 ingot + diamond_<slot>**【偏离 3：无锻造
  台】/ model 克隆钻石系】+ icon 9【暗红铜色板偏离 4，既有 84 张 md5
  不变】；2640/2640（+23 含 SmeltThenCraftEndToEnd 全链）；结构免疫
  第 77 次【S1 ≡ 锚 + 白名单 4 键】；S2 熔炼臂【无输入 600f：smelt
  complete 恰 10 s + fuel_substeps 4201 验算 + **xp orb ×1 发放面实证**
  + 合成链单测】；S6 5/5 init 点名【durability 0 / enchant_class 未知
  词带 7 词表 / strict pair / 未知材料 / fast_against 未知块】+ 非拒收
  面 2 实证留证；性能 A/B 同档【终档 savenorm EXACT 完全恒等】；详见
  `docs/archive/phase-3.6.0.md`）；
  门计数 194（**V3-1 Phase B 下界世界 v3.4.0** 门 194 全 PASS：
  下界维度【D1 增量并行成员 overworld 零 diff + D2 惰性构造【首传前
  零一切】+ D3 仅 Player 换绑 Entity::setWorld【m_world 引用→指针
  17 点机械适配】+ 非活跃维时间胶囊】+ 下界 worldgen 专属纯函数
  【坐标纯函数零噪声：基岩 0-4/熔岩海 5-31 全源静态/netherrack
  32-122/基岩顶 123-127；派生 seed worldSeed^kSaltNether 不落盘】+
  netherrack 块【hardness 0.4 MC 精确，atlas [13,7] 零移位】+
  skyless 光照 2 参【shader 零改动】+ 真传送管线【60 帧倒计时 → 8:1
  floorDiv 双向映射 → ±16 搜活跃 portal【无 → 生成 4×5 含角 + 2×3
  基岩平台走咽喉点】→ hitbox 安全 + step-up → 3×3 列盘同步 catch-up
  → 换绑 + restorePosition → 流送 engage；900 帧冷却会话态；正交
  portal yaw −π/2 MC JE】+ portal_trigger/travel 2 音效【47→49】+
  渲染 5 点门控【暗红 clear/日月星云雨不画/雾 10→96/F3 dimension
  行】+ 下界死亡 = 主世界重生 + 8 条下界行为收口记档 + **format 30**
  【player.dimension 严格词表恒写 + nether 段 + nether_entities 恒写
  + 两维 portal rescan + 交叉检】；结构免疫第 75 次免重锚**最强形**
  【下界惰性未建：S1 ≡ 锚 + 终档恰增白名单 4 键】；S2 双跳 arm 全
  headless【传送：映射验算 + 下界截图 ×2 RAW 恒等 + 落点 [1,55,−0.5]
  精确 + nether 段 26 块 = 生成框 + 平台 / 返程：±16 搜中原 portal +
  nether 段持久化 + time 帧锁定验算】；S6 6/6 点名；性能 A/B 同档
  【终档白名单 4 键 + 下界稳态 ≤ OW：render 0.349 vs 0.510 med +
  fluid/fires = 0.000 熔岩海零 churn】；详见
  `docs/archive/phase-3.4.0.md`）；
  门计数 192（**V3-1 Phase A 门框 v3.2.0** 门 192 全 PASS：nether_portal
  块【full-cell 半透盒 + destroyable false + light 11 + state_count 2
  axis】+ core/portal 纯函数族【MC 框 4×5..23×23 角可选有界扫描 45×45
  前缀和 O(1) / 激活·去激活决策【非角破去激活·角破保留 MC 精确·fire
  熄灭自持】/ 8:1 floorDiv 映射 / 站入 60 帧 step / ambient roll】+
  咽喉点钩子 + 点火 (c)【面法向相邻内 air 格】+ GUI 互斥自动关 +
  载入 rescan 孤立置 air + **零 format 29**；结构免疫第 73 次免重锚
  【≡ 锚 224468：worldgen 零 obsidian + 打火石不在默认热栏】；S2 六臂
  （激活终档 6 portal state 0 + fires 0 + flint damage 1 / 去激活 /
  角保留 / 站入 "Nether ready at (0,55,−1)" 验算 + 零位移 + 每秒重计 /
  **GUI 互斥决定性六跑 d6 站入+E+重捕获 ≡ d3 对照 RAW 逐字节** +
  d4/d5 框外面板留开条件化 / 旧侧形状互斥）；S6 4/4 点名；性能 A/B
  同档【changesApplied 9/1/3 逐位 + 终档 savenorm EXACT 零 format 最
  强形 + portal 自成本无可测增量】；Phase A 传送 = kPortalTravelEnabled
  false 桩 + static_assert 构建门，Phase B 接真传送；详见
  `docs/archive/phase-3.2.0.md`）；
  门计数 193（**V3-8 手柄支持 v3.3.0** 门 193 全 PASS：SDL3
  GameController 输入边界层——**源位掩码 OR 语义**【m_keyDown 每源一
  bit：bit0 键鼠 / bit1 手柄，isDown = 任一源，wasReleased 弓语义仅
  本源 falling 且掩码清 0 = 键鼠手柄天然双连共存 + 无手柄位级恒等
  结构免疫根】+ v1 Xbox 映射 9 钮 2 摇杆【左摇杆移动死区 0.2 数字化 /
  右摇杆视角死区外重映射 ×100 px 合成 mouseDelta / A=Space 双击飞行
  继承 / B=疾跑 / X=背包 / Y=丢弃 / LB=挖掘 / RB=使用 / Back=相机 /
  Start=ESC / D-pad 右=Tab；LT/RT/L3/R3 等 v1 不映射记档】+ 单手柄
  模型 + 连断日志 + F3 末行连接态 18→19 行 + SDL_Init(VIDEO|GAMEPAD) +
  无 config 键；2555/2555（+19 含 legacy 位级恒等 fixture）；S1 ≡ 锚
  224468 + gamepad 日志行 = 0；性能 A/B 同档 + 终档 savenorm EXACT 零
  format；**门强度记档 = 本环境无物理手柄，全逻辑单测 + 实机验收归
  用户**；详见 `docs/archive/phase-3.3.0.md`）；
  门计数 191（**V3-7 存档 gzip v3.1.0** 门 191 全 PASS：确定性 gzip
  容器【10B 头全钉 + raw deflate 6 + CRC32/ISIZE 尾，同世界逐字节
  可复现】+ 加载魔数 1f 8b 探测【旧明文档零迁移直读；遗留零迁移最
  强形式 = savenorm 新旧 fresh-60f 恰 root.format 28→29 单键】+
  save.compression 严格读【absent = gzip 用户定案，none = 旧行为位
  级恒等】+ format 29【schema 零变更 = gzip 时代标记，解析侧代码零
  改动】+ 写侧单 choke point（writeSave exit/F5/autosave 共享，
  writeAtomicFile 原子性不变）/ 读侧两消费点（readSaveFile +
  --list-saves 摘要，corrupt 槽 problem 命名不隐藏）+ gate_compare.
  py savenorm 解压步 + save/load 日志 ms + 体积变换【real-dt 性能
  证据】；结构免疫第 72 次免重锚【≡ 锚 224468 逐字节 + savenorm
  EXACT + 头 10B 实证 + 门档 6.3×】；S2 四臂（roundtrip 6.25× /
  零迁移 / none / corrupt 点名 exit=1）；S6 3/3；2503/2503（+21）；
  详见 `docs/archive/phase-3.1.0.md`）；
  门计数 190（**V2-1 前视角 v2.1.0** 门 172：
  C 键三循环，前视 = 后视同款数学翻转角执行 + aimReach D+kReach——详见
  `docs/archive/v2x/phase-2.1.0.md`；**V2-2 Steve 皮肤 v2.2.0** 门 173：
  模型 per-face 纹理通用能力【既有 mob 位级不变】+ Steve 脸 8×8 像素
  + 7 tile 图集零移位——详见 `docs/archive/v2x/phase-2.2.0.md`；
  **V2-3 教程系列化 v2.3.0** 门 174：tutorials/ 三系列（beginner 零
  改动 + 农耕 + 厨房）+ format 25 + pickup./smelt. 事件 + T 跳当前
  系列——详见 `docs/archive/v2x/phase-2.3.0.md`；
  **V2-4 天气 v2.4.0** 门 175 全 PASS：core/weather 纯状态机（推进式流
  首段恒 CLEAR【60f 基线免疫根】+ 雷独立 salt）+ rain shader 静态 300
  滴 + 天空 dayFactor 单收口（RAIN ×0.85 + 雷 5 帧脉冲）+ 交互四件
  （雨灭火/营火/燃烧效果/润耕地 2×）+ render.weather strict 默认 true
  【off = v2.3.0 位级恒等，门内三方恒等实证】+ --weather CLI + 雷 wav
  + 零 format；性能 A/B changesApplied 9/3/1 逐位 + 终档集合恒等——
  详见 `docs/archive/v2x/phase-2.4.0.md`；**V2-5 猪 v2.5.0** 门 176：
  纯数据零核心代码 + V2-2 per-face 首个 mob 消费（pig_face 显式 8×8
  脸）+ pork 食物链（+3→+8）+ 图集 99 零移位 + 字体 423——详见
  `docs/archive/v2x/phase-2.5.0.md`；**V2-6 体验打磨批 v2.6.0** 门 177：
  四子项各消费一处记档偏离——① 第一人称手臂（arm_r box 数据驱动
  pa_arm 零新纹理 + 三态门控 + 静态无摆动记档）② mob blob 阴影
  （1.5×宽扁 quad alpha 0.3 贴底格顶面 + 玩家仅第三人称）③ 拾取磁力
  （帧锁定 f(距离,帧)：6×(1−d/2.5)² 加速趋近 + 24f swirl + hasRoomAt
  不穿墙 + 插墙箭同款拉出）④ 月相（8 相 = 累计天 index%8，食相 quad
  滑移零新纹理，**绘制序 = 食相先/月后**——r=800 平面 24-bit 深度
  ~160 块分辨，PITS 371）+ 零 format；基线 60f = base18 逐字节恒等
  ——详见 `docs/archive/v2x/phase-2.6.0.md`；**V2-7 材料补齐批 v2.7.0**
  门 178：四子项全数据驱动（核心唯一新增 = 块级 per-face faces 段，
  无 faces 位级不变红线）——① planks 块化（既有 tile 零新纹理 +
  fuel_time 7.5 迁块属性 + 8 配方按名零改动）② gold/diamond_block
  （iron_block 先例 + beacon_base 布尔入列）③ spider 掉
  string/spider_eye ×0-2（纯收集记档）④ furnace_front 单 tile
  （lit = 既有火焰粒子记档）+ 图集 102 零移位 + 零 format——详见
  `docs/archive/v2x/phase-2.7.0.md`；**V2-8 sky rescan clobber 修复 v2.8.0**
  门 179：光照核心定向修复（LGT-1 记档潜伏 bug：天花板骑跨 footprint
  边界 → 后一 region rescan 覆写边界格 sky 为纯垂直值 + sky BFS 种子
  无界外源 = stale-dark/stale-partial 暗带）——修复 = sky BFS 种子盒
  +1 块 shell 环（rescan/BFS 写界/no-op skip/propagateAll 零改动；
  shell 读 = 既有 1-chunk 边界读环 → 独立性判据/confluence 零改动）+
  TDD 双回归（pre-fix 2464/544 diff 格复现）+ CPU 探针 + E2E slab
  无输入流送判别 + 零 format——详见 `docs/archive/v2x/phase-2.8.0.md`；
  **V2-9 step-up quirk 修复 v2.9.0** 门 180：player/mob 共享
  Entity::stepUp 两 quirk 定向消除——① +X/+Z 恰 1 格宽台阶踏不过
  （front 格 snapped+1 不对称 → 查贴住格）② 非整数脚高巧合对齐
  凭空抬升 1.0（flush 位置判 → 无状态真阻挡验，严格不等式）；
  整数脚高位级不变红线 + TDD 3 新 + 1 反转 + 零 format——详见
  `docs/archive/v2x/phase-2.9.0.md`；**V2-10 网格修复批 v2.10.0** 门
  181：渲染节两记档修复——① 叶子-叶子内部面剔除（块属性
  cull_same_id 严格布尔，leaves 族 3 块首消费，mesher greedy pass
  同 id 剔面纹理选择前，glass/水/cross 族红线零触碰）② alpha
  cutout discard 零代码确认（PRE-5 桶无关 discard 普查全覆盖 +
  单测钉）；**base18 第 2 次重锚 178148 B**（diff 4185 px 全叶冠
  区零泄漏论证，Phase 18 先例）+ 零 format——详见
  `docs/archive/v2x/phase-2.10.0.md`）。
- 活跃已知问题：`docs/KNOWN_ISSUES.md`；**3.x「世界扩展」= 当前执行
  权威：`docs/BACKLOG.md`**（11-04 晋升 + 逐项定案 + 同日重编号
  【原 4.x 命名改 3.x】：6 项全保留 + 用户诉求 **V3-7 存档 gzip
  （默认开 = format 29）先执 = v3.1.0**（用户开新会话后执行），其后
  V3-1 下界维度锚【超大】拆分立项；v3.0.0 = 开启版已发布【纯文档 +
  banner】；11-05 UX 行 +2 = V3-8 手柄支持【v3.3.0 执行中】/ V3-9 demo
   回放【矩阵尾部默认，双入口 + 只观察交互模型定案，详见 BACKLOG】；逐版
   release 政策 11-05 用户定案撤销逐版 release【v3.1.0–v3.10.0 只留
   v3.9.0 代表，9 release + 9 tag 删除】；11-13 用户定案二次精简
   tag【v3.12.0–v3.46.0 只留 v3.31.0 / v3.40.0 两节点 tag，33 tag
   删除；两节点 tag 各发节点 release 按顺序切分
   （v3.31.0 = v3.12.0–v3.31.0 / v3.40.0 = v3.32.0–v3.40.0），
   v3.40.0 = GitHub Latest】）；2.x 全
  任务表 = `docs/archive/v2x/BACKLOG.md`；1.x = `docs/archive/v1x/`；
  会话交接：`opencode-sessions/SESSION_CONTEXT.md`。
## 命令

```bash
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release && cmake --build build  # 构建（0 警告）
./build/bin/tokenmine_tests                                                 # 测试（3028）
./build/bin/tokenmine                                                       # 运行（ESC 退出）
./build/bin/tokenmine --frames N [--screenshot /abs.png] [--save slot] [--new] [--config path]
./build/bin/tokenmine --seed 42 --time 0.75 --log-level info                # 其它参数（--help 看全部）
```

游戏必须从仓库 cwd 启动（资源相对路径）；独立测试程序链接
`build/lib/libmc_core.a -lSDL3 -lGLEW -lGL -lz -lpthread`。

门协议工具（PITS 317 纪律：门资产可从仓库重建）：`tools/gate_compare.py`
（raw = PNG 字节比对 / norm = savenorm 比对，剥 real-dt 字段）、
`tools/perf_gate_config.json`（性能 A/B 用 config）、`tools/g139_instrument.py`
（性能插桩补丁器）、`tools/xenv.sh`（门机 X 环境）。

## 硬性规则 Top 10（违反即 bug；全文 docs/PROTOCOL.md）

1. **坐标**：world/chunk/local 严格分离，换算只在 `coordinates.hpp`；负坐标 `floorDiv`。
2. **渲染隔离**：游戏逻辑不碰 GL/SDL（renderer/ 与 window/input 边界除外）。
3. **数据驱动**：核心不 switch 方块 id（读 properties）；air 是代码哨兵（无 air.json）。
4. **错误与代码质量**：`Result<T>` + `MC_TRY` 显式传播；**无 TODO/伪代码/魔法数字/
   硬编码方块检查/删功能过构建/禁用测试**。
5. **相机**：yaw 0 = 朝 -Z、正 = 左转；pitch 正 = 上、clamp ±~89°；**鼠标转向仅在
   指针锁定时生效**（无输入运行字节复现的保证）。
6. **玩家物理**：position = AABB 底面中心；重叠判定**严格不等式**（无 epsilon）；
   防穿透 = 子步化（每子步 ≤0.4 块、≤64 子步）+ 终端速度 38。
7. **chunk streaming**：worker job 只在 **post→flush 窗口**运行（窗口内主线程只读
   World）；**光照 job：流送与流体追赶两类各至多 2 个/帧，同窗内两两位级独立**
   （99.10：判据
   `lightRegionsIndependent` = 写 reach ±1 列 + block 光 BFS 读环 +1 列双向不相交
   （gap≥4 任轴），`world/light_job.hpp` 纯函数；依赖对回退单 job 顺序 =
   pre-99.10 逐位行为；confluence 证明 =
   `docs/archive/v1x/phase-lgt1-flip.md`；99.11：流体 tick 的 changed 格 → 列粒度
   待集 `m_fluidLightPending`（`changedCellColumns` 合并同列），
   `planFluidLightJobs` 按 set 序取至多 `kFluidLightColumnsPerFrame = 2` 列/帧
   发 worker job（newTerrain=true 强制天空传播 = 99.9 跳过的流体洞修正），
   跨类同窗仅当对每个流送 job 列都独立（失败候选跳过留待下帧）；净变 chunk 走
   job-local `dirtyOut`，flush 后主线程统一 markChunkDirty → 流体列重烘
   （99.4 纪律）；卸载驱逐待集死列防无界增长）。
8. **确定性**：昼夜/Mob/箭/粒子 = 固定 1/60 帧步长；生存计时器（饥饿/进食/破坏/
   坠落/实体 age）= 真实 dt；截图只在帧边界字节一致。
9. **面表绕序**有回归测试守护（`FaceWindingIsCounterClockwiseFromOutside`），勿改
   顶点序；光照 = `max(sky − (8/15)×(1−df), block)/15 × faceShade`（顶 1.0/±X 0.8/±Z
   0.6/底 0.5；LGT-3 仿射撤退 + kNightSkyLevel 7 月光地板；per-draw 光覆盖 =
   PRE-6/LGT-4 掉落/光束，覆盖后强制复位）。
10. **出生点**：4×4 chunk 演示区列，按 `kSpawnCandidates` 自动找干燥陆地
    （h > seaLevel 且出生 AABB 内无 solid）。

## E2E 协议（摘要；全文 docs/PROTOCOL.md「E2E 协议」）

- **零并发 :0 活动**（用户手离开鼠标）+ 每拍截图前 `unmap_covers`。
- **无输入运行**：×2 全帧字节一致 + skygate（FRESH 模式色）+ base 门
  `/tmp/opencode/base18.png` 字节一致（新系统需论证"无输入下零活动"= 结构性免疫）。
- **输入驱动运行（xdotool 脚本）**：**存档状态（含 yaw/pitch）是确定性权威证据**——
  全帧字节一致受 SDL 指针锁定 grab delta 环境限制（一次性相机旋转 ±0.01 rad = 4 px；
  缓解 = warp 实际原点 + (632,352)、同批同 warp、手不动；存档 yaw/pitch = 漂移探测器）。
- 输入锚定窗口发现时刻，D ∈ [0.1, 0.5] s；tick 类断言需 ≥1.6 s 裕量（1/60 双累加
  边界：36 s 饥饿 tick = 帧 2161，20 s 饥饿伤害 = 帧 1200，1.6 s 进食通道完成 = 帧 97）。
- **HUD 红心检查**（心带 y[646,661] x[551,729]）：无输入运行 = 0（>50 = 污染废拍）；
  输入运行 >50（输入生效）。

## 阶段流程（每个 phase 按此顺序）

1. 用户确认方向 → 2. 实现（数据驱动、无 TODO）→ 3. 构建 + 全量测试（`-Werror`）→
4. E2E（base 门 + 回归对 + 场景专属验证，按上面协议）→ 5. 文档（CHANGELOG v2.x 条 / BACKLOG v2.x 表 + 变更记录、
KNOWN_ISSUES、opencode-sessions/SESSION_CONTEXT）→ 6. **显式路径列表** git commit（永不 `git add -A`；
永不提交 `opencode-sessions/` 下任何文件（本地）；**message 格式（11-06 用户定案）=
一句话标题 + 精简多行正文**——标题 = 版本 + 一件事；正文只留关键定案/门结论/测试数
（细节归阶段文档，不写长句））→
7. 中文阶段报告（标准结构：实现内容/变更文件/测试/构建与验证结果/已知问题/下一步建议）。

## 坑位 Top 8（全文 docs/PITS.md，406 条；pre-3.x 条目在 docs/archive/PITS_PRE3X.md）

1. **SDL grab delta**（P28）：输入 E2E 全帧字节一致不保证——存档 yaw/pitch 为漂移
   探测器；驱动 warp 用实际窗口原点（实测 (4,64)）+ (632,352)。
2. **物理光标**（P5）：指针未锁定时 SDL 仍投递 mouse motion → 无输入 E2E 必须零
   :0 活动，红心检查 = 污染哨兵。
3. **粒子视觉验证视角**（P29）：直下视角可视锥不含破坏粒子——必须斜视角（pitch
   −1.02 级）；帧差分析先排除已知 UI 变量（饥饿/HP 图标也在 diff 里）。
4. **splitmix64 是纯 finalizer**（P29）：不推进 state——推进式流必须
   `state += 0x9E3779B97F4A7C15ULL` 后再 mix（同 burst 同值缺陷根因）。
5. **`std::string::replace(pos,len,const char*,n)` 截断**（P28）：只取替换串前 n 字符。
6. **`--save slot` 第二次运行会加载第一次写的存档**（P15）：E2E 对跑每拍从源副本
   `cp` 新鲜存档。
7. **按住破坏会自动续破下一块**（P15）：输入脚本的释放时机 = 破坏完成 + 余量，
   余量内的按住对下一块产生确定性裂纹进度。
8. **像素验证**：`glReadPixels` 必须在 `swapBuffers()` 后（前缓冲）；
   `magick ... txt:` 输出 `(r,g,b,a)` 开头 `(` 破坏数值转换，awk 取 `$2`。

## 禁止事项

- `config/config.json` 是**已提交文件**（P32 起：用户调值 view_distance 80 /
  day_length 600 + `player` 默认节）——**不还原用户的调值**；内容改动仅在用户
  要求时做，提交用显式路径。
- **永不 `git add -A`**——提交用显式路径列表。
- `opencode-sessions/` 目录（SESSION_CONTEXT/kickoff_prompt 等）本地专用（`.git/info/exclude`），永不提交。
- 无 TODO/伪代码/硬编码检查/魔法数字；新内容一律走数据文件 + 注册表严格校验。

## 文档地图

| 文档 | 内容 | 何时读 |
|---|---|---|
| [docs/GAMEPLAY.md](docs/GAMEPLAY.md) | 玩法指南（操作/生存循环/战斗与食物/工具路线/昼夜） | 玩法问题 |
| [docs/MECHANICS.md](docs/MECHANICS.md) | 机制详解（3.x 期持续刷新中；2.x 全史细节证据在 v1x/v2x 阶段存档；世界/渲染侧 = `docs/MECHANICS_WORLD.md`） | 改玩法逻辑前 |
| [docs/CONTENT_GUIDE.md](docs/CONTENT_GUIDE.md) | 数据驱动内容添加（biome/方块/配方/Mob/hotbar）+ worldgen 参数；配置/存档/资产纪律 = `docs/CONTENT_GUIDE_CONFIG.md` | 加内容/调世界 |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | 目录结构 + 核心架构（模块/线程池/存档格式/帧管线） | 改架构前 |
| [docs/PROTOCOL.md](docs/PROTOCOL.md) | 开发协议：命令/技术栈/硬性约定/测试/**E2E 协议** | 写代码与验证前 |
| [docs/PITS.md](docs/PITS.md) | 坑位合集（492 条，都踩过；pre-3.x → `docs/archive/PITS_PRE3X.md`） | 遇到怪问题 |
| [docs/KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md) | 已知问题清单（活跃；pre-2.0 已修复索引 → `docs/archive/PRE2.0-FIXED-INDEX.md`） | 阶段验收前后 |
| [docs/archive/v0x/ROADMAP.md](docs/archive/v0x/ROADMAP.md) | 0.x 时代 Phase 0–29 规划（已归档） | 了解历史 |
| [docs/CHANGELOG.md](docs/CHANGELOG.md) | 版本历史（3.x 时代逐版明细，v3.0.0 起；2.x 全两批 → `docs/archive/v2x/CHANGELOG.md`、v1.x → `docs/archive/v1x/CHANGELOG.md`、v0.x → `docs/archive/v0x/CHANGELOG.md`） | 查某版改了什么 |
| [docs/BACKLOG.md](docs/BACKLOG.md) | **3.x「世界扩展」任务表（执行权威）**（11-04 二批收官晋升 + 逐项定案 + 同日重编号【原 4.x 命名改 3.x】：6 项全保留 + 用户诉求 **V3-7 存档 gzip（默认开 = format 29）先执 = v3.1.0**，其后 V3-1 下界维度锚拆分立项；2.x 全任务表 → `docs/archive/v2x/BACKLOG.md`、v1.x 表 → `docs/archive/v1x/BACKLOG.md`） | 取下一个任务 |
| [docs/archive/v1x/](docs/archive/v1x/) | 1.x 阶段细节存档（181 份 phase，只读历史）+ HISTORY.md 全史 + v1x/CHANGELOG.md + v1x/BACKLOG.md | 深挖 1.x 某阶段 |
| [docs/archive/v0x/](docs/archive/v0x/) | 0.x 时代文档（ROADMAP 规划 / DISCUSSION 记录 / v0x/CHANGELOG.md） | 深挖 0.x |
| [docs/archive/v2x/](docs/archive/v2x/) | 2.x 阶段细节存档（20 份 phase，全两批，只读历史）+ v2x/HISTORY.md 全史 + v2x/CHANGELOG.md + v2x/BACKLOG.md | 深挖 2.x 某阶段 |
| `docs/archive/phase-3.x.0.md`（新阶段放 docs/archive/） | 3.x 阶段细节存档（收官后沉 `docs/archive/v3x/`） | 深挖某阶段 |
| `opencode-sessions/SESSION_CONTEXT.md`（本地，不入库） | 会话交接：最新状态/提交列表/下一步（+ kickoff_prompt 启动 prompt；SESSION_CONTEXT_PRE2.0 / LEGACY_STATUS_P30 / SESSION_HISTORY / 门资产 → 同目录 `archive/`） | 任何"继续"会话 |
