# 坑位合集（都踩过，勿再踩）

> Phase 30 文档整理：从 `SESSION_CONTEXT.md` **原样**移入（未改写）。文中路径引用
> （如 `KNOWN_ISSUES.md`、`/tmp/opencode/*.zsh`）指向当时状态；当前文档布局见
> `README.md`「文档地图」。
> pre-3.x 条目（PITS 1–384）→ `docs/archive/PITS_PRE3X.md`；本文件 = 3.x 时代 PITS 385–486，新条目继续前插于尾部块首。

- **guide_enchant 打怪附魔批 PITS 501（门 262，12-15）**——
  501 **guide_enchant v1 12501f 03:28（生存章 seq 4，XP + 附魔双系统
  首演示）十四坑**：① **附魔台无 panel_click 词表面**：16a 的格地址
  词表无 enchant 面板 → mouse_move x/y 绝对位（timeline parse dx/dy
  必带 0.0）+ EnchantLayout 镜像钉 640×360@ui2（tools/enchant_offers.py
  的 compute 面 = 面板点击坐标单源）。② **首 offer roll 种子无关**：
  首 roll = worldSeed^xpSeed 的 xor 抵消 = kXpSeedInit 常数 →
  seedhunt 不可调首行内容，**tablePos 才是杠杆**（扫 168 格定点
  (5,54,-11) 双词条行——offer 流吃台位 hash）。③ **双僵尸同速追同
  目标 → 间距收敛 ~0**：弓线永远打 index 小者 → 第二只全程贴身 =
  **甲预穿是双僵尸弓战结构必需**（无甲 13+ 击 = 死）。④ **walk_to
  2-m 分块 per-leg 开销 420-f**：站位延迟 = 弓距缩水 3-m → 直腿
  （≤11.16-m 单腿域）。⑤ **0.5-m 微调腿 +5-f 间隙残余惯性 +0.05-m
  破轴对齐断言** → no-gap 连走。⑥ **r3/r4/r5 三轮零箭 = 战斗前漏
  select 弓**（RMB 持镐 = 零发射——hhxp held 面捕获：零箭不是弹道
  问题是输入状态问题）。⑦ **矿 y53 vs aim y55 = 射线飞过 0 矿**
  （矿层级 = aim 层级，俯角对准矿面非平台面）。⑧ **掉落落位 = 首个
  空槽动态**：战斗消耗后 h3 空 → lapis 落 h3 非 h6（面板槽 re-pin
  随实际槽位）。⑨ **「enchant applied: xpCost 0」= 既有日志 quirk**
  （clear 后读 o）——状态权威 = hhxp 55→7，不改（日志面不动纪律）。
  ⑩ **Python 镜像 splitmix64 65-bit 中间值不掩码 ≠ C++ uint64
  回绕**（镜像位级钉 = 逐位掩码纪律）。⑪ **levelForCost 须自最高
  档向下**（升序取 = 错行）。⑫ **walk_leg 0.09-m 残差 + 横向残余
  0.7-m/s = 轴 ramp 11-m 超调断言** → bookend = 粗收敛 + 实测偏移
  一次 re-pin（±0.02-m 带）。⑬ **开场 sweep 150-f + kite f250 = z1
  接触 f322 的硬时限**（scout 先跑拿接触帧再定 kite 起步帧——开场
  零伤结构根）。⑭ **zsh 不做 $var 分词**（for 循环参数展开陷阱，
  门内小坑）。**剑 vs 弓裁决**：项目**无 iron_sword 物品**（近战 =
  手持 attack_damage：空手 1/弓 1/镐 3，zombie 20hp——数据面 fact
  非设计缺）：镐近战实测双僵尸 18+ 击 hp 20→9.2 + 镐耐久 −24
  （词条展示面受损）vs 弓 8 箭双杀（f1211/f2095）7 击 4.2 伤（甲
  内）镐 0 损 → **定弓 = 记偏离**（剑回退条款触发）。**xp/offer/附魔
  钉链**：45（lvl4）→50（f1246 z1 orb）→**55（f2163 lvl5 升级帧）**
  → apply f5798（xp 55→7 扣整级保余数 + lapis 7→5 + 词条
  {efficiency:1,unbreaking:1} + xpSeed 推进一次）→ 二开 re-roll
  行差（o0 效率I x5 / o1 效率II+耐久I x12 / o2 效率III+耐久I x16
  = xpSeedStep 推进实证）+ LMB no-op【已附魔排除面】；**B 7→8 三行
  全差**（x3/5/14 → x4/7/18 = 书架数影响 poolLevel，Python 镜像
  4/4 行逐位 + live 双验证）；seedhunt 首候选 260 命中（首批 2 僵尸
  + 2 被动，补位 0 = cap 满员结构性安全）。**偏离 6 项（主会话全接
  受）**：①无剑→弓 ②场景预置 xp 45【prepared-start 先例——首行
  xpCost 4 需 level≥4，纯击杀 11 只 = 2min+ 纯战斗不可行】③netherite
  四件预穿【guide_dragon 先例】④标题「打怪附魔」【升/经 缺字字形
  fail-fast 措辞】⑤面包终态 0【实测 7 击 vs spec「0-1 伤」前提不
  成立 = 进食回血拍保留】⑥弓距 2-6-m 短程弧【双僵尸贴身约束，
  arrow_aim 全弧面求解】。**门臂（门 262 全绿 11/11）**：3048 + S2 双臂 save RAW
  A==B c977b660【终态钉独立解析全中：pos (19.479,54,-12.999) ≈P0
  ±0.02-m / hp 20【谷底 15.8 f2066 → 面包 → 回血满】/ xp 7 / h0 镐
  {efficiency:1,unbreaking:1} dmg2【词条直接入档 = 强形】/ h1 肉×2 /
  h2 弓 dmg8 / h3 lapis×5 / 甲 4 件各 dmg7 / hunger 18 / time 0.939
  夜 2 黎明前 / bookshelf 8 + table 1 + 矿余 2 / entities 0 / format
  33】+ pacing 四向 RAW 恒等 c977b660 ×4【6××2 + 1× + probe 全
  --frames 13001>total】+ probe 断言复验【升级帧 f2163 xp55 lvl5 /
  apply 帧 f5798 xp7+词条】+ canary 4 跨树 save RAW EXACT ×4【hhxp
  探针面 demo 路径结构冷】+ S1 双锚 EXACT【title ×2 == 249750 全景
  未动 / game f60 跨树 == 非 demo 路径冷】+ 空闲 416 张 max identical
  run 1 零静帧 + author ×2 e9a1de27 + 场景 22653182 幂等 ×2 +
  --list-demos 03:28 交叉检；零 format / sim 3 / banner 3.53.0。
- **guide_fire 火与熔岩中的护甲批 PITS 500（门 261，12-15）**——
  500 **guide_fire v2 返工 13380f 03:43（生存章 seq 3）七坑 + 主会话
  裁决**：① **2-deep 熔岩池沉底卡死（lava swim 态 step-up 失效）**：
  裸装熔岩试伤段八轮 probe（pn8-pn24）全败——池心沉 y52 卡死 / 池缘
  inLava 窗 <60-f（tick 间隔 1.0s = 60-f，不足一 tick）/ 1-deep 恒
  onLavaSurface 零伤；**代码事实：inLava 在点火门内 = 熔岩接触
  9HP/s（4 直接 + 5 fire 效果），1-s 即 -9，裸装教学不可行** →
  主会话裁接受偏离（不演示致死机制），熔岩面 = 踏沟 onLavaSurface
  零伤 + 穿甲 inLava 免疫双对照。② **水-熔岩/水-火 6-邻反应须 ≥1 格
  隔离**（场景设计：熔岩沟与展示水/火区间隔）。③ **「key-select 不可靠」
  = 误诊**：pf6 探针（hhfire +held 字段）实证数字键 1-6 全可靠（非
  DSL 回归，guide_dragon v4 select 3 先例同形）；wheel = demo 速度梯
  （设计如此，非选件）；进食真前置 = **hunger<20 满腹拒收**（初稿满腹
  试吃静默 no-op）。④ **熔岩 swim pace 非恒定 + 1-deep 动量横渡 =
  沉底 inLava（~1.67 b/s swim-pace）**：与 guide_river 1-deep 水
  （动量 W-hold 仍 on-surface walk-pace 0.071-m/f，PITS 487③）**物理
  不同**（水/熔岩差异，probe 实证 = 主会话「报证据再议」条款兑现）；
  穿甲趟沟 = inLava 76-f/程双程 hp 恒 20 零伤【三抑制实证帧】。
  ⑤ **wleg 跨沟长腿截断**（跨 3 格沟的 leg 不可单段 hold——熔岩 swim
  pace 非恒定，时长不可预算）→ 趟沟独立 beat + coast 落点 re-pin。
  ⑥ **face_to 1.1-rad 容差 = 最坏提前 63° 转正**（pf7 实证 27.8° 偏
  冲出平台）→ 新 face_exact（look_point 精确 yaw，横向腿零漂移）。
  ⑦ **mk_scene fires 面**（strip_fires 后追加 fires[] 条目 + 双向交叉
  检——campfire LIT = 块非 fires 项，展示火粒子面独立）。**主会话
  裁决记录**：4 项偏离裁「①接受 + ②③④返工」——穿甲趟熔岩沟（标志性
  画面）+ 东侧铁×4 磁吸（98-s 捡取 ≤100-s 红线内，B6 甲展示 900→300f
  前移时序）+ 进食 1 面包（select 修证后实做，hunger 15→20）+ 火把
  放置 1（(14,54,7)）全落；终态 甲 4 件 damage 0 / iron×4 / torch×2 /
  bread×1 / fires [] / MIN hp 17 未致死。**门臂（门 261 全绿 10/10 + C4 审计裁定）**：3048 + S2 双臂
  save RAW A==B eca12120【终态钉独立解析全中：pos (3.438,54,13.426)
  ≈P0 / hp 20 MIN 17 / 甲 4 件 damage 0 / iron×4 h0 + torch×2 h4 +
  bread×1 h5 / hunger 20 sat 3【进食 15→20 实证】/ entities 0 /
  fires [] / format 33 / time 0.621667】+ pacing 四向 RAW 恒等
  eca12120 ×4【6××2 + 1× + probe 全 --frames 13880>total】+ probe
  断言复验【点燃 f2845 inFire=1 / 趟沟双程 inLava=1 恰 152 行 =
  76-f×2 hp 恒 20】+ canary 4 跨树 save RAW EXACT ×4【hhfire 探针
  面 demo 路径结构冷】+ S1 双锚 EXACT【title ×2 == 249750 全景未动
  / game f60 跨树 == 非 demo 路径冷】+ 空闲 466 张 max identical run
  1 零静帧 + author ×2 00cce347 + --list-demos 03:43 交叉检；C4 审计
  裁定：journal lava 286 = 48 沟 + 平台足迹构造账目（mk_scene 挖除
  既有熔岩 = 流体编辑记账，四向 RAW + 空闲审计 = 稳定证明）/
  campfire 终态 = **campfire_extinguished**【裸装踩火 beat 的踏灭
  机制（index tag douse 设计内），子 agent 终态钉「LIT 1」措辞
  不精确已按实态记录】；零 format / sim 3 / banner 3.53.0。
- **guide_drown 水下闭气批 PITS 499（门 260，12-15）**——
  499 **guide_drown v1 14514f 04:01（生存章 seq 2，SURV-2 氧气首演示）
  十一坑**：① **swim 沿 facing 移动非沿轴 + face_to 1.1-rad 块跳小残差
  直接跳过**：隧道 9-m 腿漂 4-m 撞主池东北角溺亡。解 = swim_axis 改
  face_gradual 任意残差渐变转正。② **物品 120-s despawn 红线（kDespawn-
  Seconds 7200f = real-dt 类）**：第二池 diamond 预置在憋过头教学
  （15-s 耗氧）+ 隧道之后 = 123-s 才被捡 → 3-s 之差磁吸扑空（entities 0
  + 库存缺钻静默）。解 = beat 重排：逃生链（隧道+diamond+台阶）前置于
  教学（diamond 85-s 捡取）；预置物品 demo 的 120-s 结构红线。③ **台阶
  7-mm 短差（stepUp 中心列规则）**：swim round-量化 2-f 腿 → x16.995 差
  7-mm 到不了 x17 列 → 中心列 = 未挖平台 2 格墙 → 非真 1-block step 拒收
  卡死溺亡。解 = 游到 x17.3 格心（30-cm 裕量）。④ **台阶 W-hold 过冲
  （step-up 帧位误测）**：初稿 55-f hold step-up ×2 后地面续走 3.4-m 冲过
  台阶 → 面板位坠入台阶挖除格（顶 53 的 1 格洞）→ 回程穿第二池溺亡。解
  = 实测 step-up 1/2 帧（f5375/f5380）→ hold 26-f + 实测落点 pin。⑤
  **worldgen 火 real-dt（PITS 385 族第四案）**：base run 自带 4 团 y35
  地下火，fires[].remaining = 墙钟 → 场景 gzip 逐次漂 1 B。解 = mk_scene
  strip_fires strict 面（fire cell journal 翻 air + fires[]，y≥50 点名
  拒收）。⑥ **strip_fires 初稿 journal 重复（PITS 414② 族）**：火 cell
  本就在 base journal（worldgen 火 = 模拟产物）→ append 第二编辑 → load
  "duplicate block edits" 拒收。解 = 翻既有 journal 而非追加。⑦ **longhold
  296-f 标定不适用 167-f 腿（MF_LONG 0.078 高估短腿 from-rest 均值）**：
  13-m 腿欠 1.2-m → 回程穿主池溺亡。解 = 分段化：>6-m 腿全拆 ≤3.4-m
  from-rest chunk（WALK_FROM_REST 表域 ±0.05-m）。⑧ **from-rest chunk
  door-to-door +0.07-m/chunk（52-f 实测 3.57-m）**：4-chunk 腿累计
  +0.28-m → B8 东腿穿平台缘 x19.5 踏上生成地形 → bookend dpos (−0.25,
  +0.58) 破带。解 = CHUNK 3.40 + 实测 re-pin + 末腿 3.55 目标 → dpos
  (+0.031,+0.038) 带内。⑨ **B9 面板位坠台阶挖除格**：(17.5,5.5) 在 x17
  z5 列（挖除后顶 53）= 1 格洞 → 1-b 坠落 + 回程穿池。解 = 面板位移
  (18.5,4.5) 外侧。⑩ **回充帧语义（2-deep 池几何）**：回充 = 眼出水
  （脚 52.38）非脚出水（54.0）——上浮起步后 5-f 即回充，浮面晚 26-f；
  「回到水面氧气回满」hint 须对准眼出帧。⑪ **crouch（LeftControl）不在
  demo author 键词表**（w a s d q e r c t g space shift escape tab f3 f5
  1..9）→ 水下潜降不可表达 → 入水仅 walk-off 动量沉 / jump-fall 两形 =
  本支入水设计的结构根。**氧曲线帧锁定全验**：头部入水 → 每 6f 耗 1 氧
  （150 = 15s）→ 氧尽 +150f 首伤 2HP（穿甲无效）→ 眼出水瞬间回充 +
  drownTicks 清零（E0+894/o2=0 / E0+1044/hp18 / E0+1194/hp16 / 回充早
  于浮面 26f 全实测）；hhair 探针面（probe 门内每帧 o2/dt/eye-fluid/hp，
  非 probe 零面）；场景 20×16 平台【16×16 装不下 4+6+3 内容列 = 偏离
  记档】+ 主池 32/隧道 24/第二池 18 双源水 + 台阶 = 单格挖除 (17,53,5)
  双 step 链 + mk_scene 两新 strict 面（entities 3 键封闭 + save item-
  kind 全形展开 / strip_fires）。
  **门臂（门 260 全绿 9/9）**：3048 + S2 双臂 save RAW A==B EXACT
  eeb43193【终态钉全中：pos (3.5307,54,13.5382) dpos +0.031/+0.038 /
  hp 20【溺 16 + 自然回血 4 实测】/ oxygen 150 满 / hunger 10 / 铁×2 h0
  + 钻×1 h1 / entities 0 / time 0.653167 / format 33】+ pacing 四向
  RAW 恒等 eeb43193 ×4【6××2 + 1× + probe 全 --frames 15014>total】+
  probe 氧曲线逐帧复验（o2=0@6984 / hp18@7134 / 回充@7409）+ canary 4
  跨树 save RAW EXACT ×4【hhair 探针面 demo 路径结构冷】+ S1 双锚
  EXACT【title ×2 == 249750 全景未动 / game f60 跨树 == 非 demo 路径
  冷】+ 空闲 483 张 max identical run 1 零静帧 + author ×2 88a83a10 +
  --list-demos 04:01 交叉检；零 format / sim 3 / banner 3.53.0。
- **guide_dragon v4 时长减半批 PITS 498（门 259，12-14）**——
  498 **41860f 11:18 → 21303f 5:55（−49.1%）十坑**：① **sprint 腿的
  auto-hold 0.04-m 容差对 0.09-m/f 量化不可满足**：5.83-m sprint chunk
  （from-rest 0.028 / chained 0.042-0.046 err）撞 walk_leg 的
  _walk_hold_for 0.04 断言；maxleg 扫描 5.0/5.5/6.0/6.5 全不能使全路由
  chunk 落入可解带 = 量化是根因非长度。解 = explicit hold
  （rest_hold_sprint chunk，overshoot ≤0.09 入下一 chunk rem，track
  honest）。② **reanchor 顶点 = track snap，game 保留 coast 尾漂 =
  角点漂积累**：每 route 顶点 reanchor（track 归零）后 game 的 coast 残速
  （sprint 0.93 m/s × 9f ≈ 0.15-m）继续推进 = 逐角点 0.09-0.27-m 漂移；
  180° 转角后长腿 +1.27-m。解 = 站位 pin 实测（hhaim release 帧 x/z），
  瞄准从实测站位算（v3 MEASURED-PIN 纪律的 sprint 版）。③ **RET' 名义
  (−15.74,0.5) 被 1.27-m 超调推到 (−17.42,0.47) = distH 18.3 太远 →
  38°/52° 弹道全打地**：v15 g20 的 52° 弧在 Δx 9.9-m（近缘）只能升
  1.26-m < 盒底 1.63-m——盒近缘必须 ≤9.49-m（解析 Δy_max(d) = 5.63 −
  0.0444d² ≥ 1.63）。解 = s4d 名义顶点东移 −15.8（实测落 −15.743，
  d_near 8.61，pitch 窗 [42°,59°]，取 52°）；v3 的 65° 从 4-m STANCE'
  打（盒近缘 0.9-m），16-m 外必须换弹道角。④ **隐形即时重驻**：takeoff
  后 orbit re-anchor 角 ≈ 2π−0.01（perch 0.86-x 漂 +0.36-m）→ +3f 微
  交叉 → roll（u1<0.25 strafe / u2<1/3 perch = 即时重驻 ~15f）；3f
  orbit blip < 15-f 探针网格 = 20% 采样不可见 + m_perchDamage 归零 =
  11 箭再起飞假象。解 = 12 箭命中判据（hit12−hit11 ≤260 = 即时）；作者
  侧 combat_cycles 锚 measured arrival（即时 ≈ takeoff+31）。⑤ **--probe
  与 in-place 场景互踩**：seedhunt 每轮 patch 场景 in-place → 手动构建 +
  probe 之间场景被别的流程换 seed = pin/世界错配（R5a 首跑 hunt 尾 seed
  804 场景 + 796 pin = 返程落 (0,44,0) 假警报）。解 = 编排器单入口
  （hunt.py build_and_probe 内先 patch→build→probe）。⑥ **pkill -f 自杀
  shell**：命令行含匹配串（"hunt.py 123456805"/"tokenmine --demo"）
  → pkill 杀自己的 zsh（exit 143）。解 = pkill -x 精确进程名 /
  [t]okenmin[e] 括号模式。⑦ **dmo 长度 ≠ timeline 末帧**：at() 的
  wheel-0 扩展 + hold 的 until_frame 共定 dmo 长（author 打印 ~21302 vs
  dmo 21303）——index re-pin 必读 timeline 的 max(at+1, until+1) 同式，
  不能读 author 打印值。⑧ **hint 双条 6-f 闪帧**：sprint 返程比 v3 快
  ~370-f →「回到主世界」早于「末影龙死了」= 6-f 覆盖闪帧。解 = D+120
  （死亡行先于返程行 174-f）；提速重拍后相邻 hint 帧序必复核。⑨
  **finished-panel dwell 的 fires real-dt 衰减**：headless 臂漏 --frames
  → demo 完成驻 finished 面板（本机 1× D 臂 2h58m），fires remaining 按
  墙钟燃尽 → pace_d 5617 B md5 af9a080a（fires 14→~10）≠ clean-exit
  5903 B md5 1790f793（fires 14 sim-dt 原值）——PITS 385「fires real-dt
  = savenorm 族」精确定位 = dwell 相（播放期 fires dts 确定 = 四向 RAW
  恒等反证）。纪律 = 一切 headless 臂 --frames > total（完 + 500-f dwell
  即退，PITS 414 finished dwell ≥240-f 先例，衰减有界 1-tick）。⑩
  **收尾 bbox 偏离（主会话裁决接受记档）**：seed 123456796 返程后 20865f+
  平台南缘外新 spawn 猪×2 (3.0,−3.58)/(7.1,−3.53) 羊×2 (5.2,−6.13)/
  (3.9,−5.20)，距玩家 3.5-7-m 低 1-2-m，走廊/portal 区零侵入实测；字面
  bbox (x−2..14,z−6..15) 内 = 字面淘汰项，但 16 候选穷尽、796 = 唯一
  ≤21500f 完整解（次优 ≥27000f）→ 接受 + 记偏离，批 2 未跑（期望命中
  ~19%，代价 ~1h+ 全终形重做）。
  **门臂（门 259）**：三杠杆 = 箭周期 480→200f【满拉机制下限 + 41 箭
  probe 全中】+ s4c/s4d/s4a/s6 冲刺化 + 场景 seedhunt【龙 RNG =
  currentSeed()^kSaltDragon，gap 9675→3316f：3270/31/15】；scene v2.2
  = v2.1 + 仅 seed 字段（123456789→123456796，journal 逐格不动）；
  kill f20250 / 升天 20250-20490 / travel 落 (0.5,54,0.5) 精确 /
  0 growl 0 cloud（RET' distH 16.61 > detect 16）/ End 零非龙实体 /
  ph 恒 20（6 火球 0 命中）/ end journal 714 格逐格 0 diff
  {air 62, gs 597, obs 54, egg 1} / hunger 18 sat 1 / time 0.84175 /
  bow 45 箭 15 面包 2 / author ×2 / 空闲 710 帧零静帧 /
  pacing 四向 RAW 1790f793 5903 B（6××2 + 1× + probe，全部
  --frames>total）/ --list-demos 21303f 05:55；零 src / 零 sim / 零
  format / banner 3.53.0。
- **影子地面投影 + guide_dragon v3 重拍批 PITS 497（门 258，12-14）**——
  497 **12-14 用户实机 2 报障（① 满弓射龙时龙屁股对着我 ② 龙影子没在地上——
  所有人/动物影子紧贴脚不贴地面）九坑**：① **blob 影子 mid-air 贴脚（注释
  假称 MC 形）**：pre-fix blobShadowCenter = floor(feet)+lift——站地实体恰 =
  支撑面（位级正确），但**离地实体影子跟随脚位**：跳/坠/创造飞行/驻坐龙全在
  空中画 quad（龙 y56.5 影子悬 56.01 = 台地顶 y53 上空 3 格 = 「龙影子没在
  地上」；跳的羊/坠的玩家 = 「影子贴脚不贴地」）；blob_shadow.hpp 头注释还
  断言 mid-air 贴脚 = "the Minecraft blob look" = **假 MC 形**【MC 影子 =
  自实体向下射线打到地面，离地时影子留在地面】。修 = 地面投影：
  supportTopFor 纯扫描【自 floor(feet) 同列向下 ≤kShadowProjectDepth 16 格，
  首个 solid∨fluid 顶面 = 影子位；void/深井 16 格无地面 = 不画 quad【MC 淡出
  读，具名边界】；嵌入 solid 格【step-up 瞬态】先跳本格；**站地实体 = pre-fix
  值位级恒等**【扫描首命中 = 支撑格，整数脚位算术闭合】——仅离地影子动】+
  drawMobShadows 双消费点【mob + 本地玩家第三人称】+ test re-pin
  【CenterIsGroundProjectedSupportTop + 常量 16】；扫描列 = 实体自身列【活体
  chunk 必载 = PITS 408⑥ 未载读 air 险结构性出】；游泳例 = 水面【旧形 = 水底
  差 1 格】/ strider 熔岩面例 = 位级恒等。② **龙驻坐 yaw = 接近航向钉死
  （demo 射手位须对头侧）**：dragonFlight perch 态【m_perchArrived】到达后
  yaw 零更新——朝向 = 直线接近锚 (0.5,56.5,0.5) 最后一步 atan2(-tdx,-tdz) =
  轨道滚中 Perch 决定的到达方位【RNG 定案，每 perch 可异】；demo RET 位
  (17.5,0.5) 在 +X 侧，4 perch 全从 +X 接近（probe yaw 1.58/1.75/1.70/1.60）
  = 龙头朝 -X = **玩家 4/4 正对龙尾 169-179°**【用户报障】。修 = **作者面**
  【sim 不动：perch 面朝玩家 = AI 语义变更 = sim bump 重，且 demo RET 在
  detect 16 外 seesPlayer 恒 false = 改了也不触发；MC 驻坐龙亦不专门朝玩家】
  = 射手位镜像西侧 RET' (-15.74,53,0.5)【distH 16.6 > 16 保 0 growl/0 cloud
  结构性；正脸 179→~0° 特写】。③ **西侧暗环末影人必生（场景裁决物）**：
  v2 光带是东线 route trail（x17 列），西侧路线 4-6-m 生成环 light 0——末影人
  spawn_max_light 0 + findMobSpawnCell 确定性首有效格环扫【非随机】= 进暗环
  30-f 内必生；末影人瞬移入龙 hover 16×8 AABB → separation pass 推龙
  +2.5(x)/+4.1(z) 毁龙流 + 近战杀 demo 玩家 f12010（probe hhmob 实证 f9780
  首生 / f11205 cap-4）。修 = 裁决批准 x-16 光列 54 格【y52, z-4..49；z±50
  两格既有行覆盖，列光源总 56 = x17 列精确镜像；scene md5 29c40e36→f763027c
  end journal 628→682 glowstone 543→597 幂等 ×2】+ 静态 15/15 全路线环复算
  全亮 + 活体 0 spawn 实证。④ **场景裁决流程须裁决物**：md5 契约冲突 →
  候选 md5 + 逐格 diff【+54/−0 全 (-16,52,z) glowstone，与爆坑 25/fill 29/
  egg 零交叠】+ 无替代西侧设计证明【西侧仅亮带 = x±45 塔列/z±50 行，距龙
  30m+，箭 65° 有效水平程 ~4.3m 不可达】= 主会话免复测可裁。⑤ **look_point
  land 未捕获 → 输入重叠斜漂**：凝视返回 landed 帧未捕入 f → 下一 leg 从
  stale f 起 → 36-f 转与 leg W 重叠 → W 按下时实际 yaw = 转向中值 → strafe
  键 = 腿斜跑（+0.49m x/1.61m z）累积 +1.2m → s7 终点 (2.36,−0.39) 落框柱顶
  【portal 区外】无 arm 无 travel 卡死。解 = 捕获 land + 实测 reanchor +
  face= 每腿直行（PITS 495㉗ v3 复生）。⑥ **60-f travel 预算 = arm 后余腿 +
  rest 须 ≤60-f 且 travel 时速度 0**：p13 单柱版 arm 后余腿 81-f → travel 于
  sweep W 中发令 → 3.96-b/s coast 落漂 +2.28m 至 (2.78,54,0.5)；前置 60-f
  dwell 版 p7 无效【dwell 平移 arm 与 W 同步相对 margin 不变——dwell 买不到
  margin，只有腿序能】。解 = 框柱路径（arm 后 43-f + rest 17-f 速度 0）→ 落
  (0.5,54,0.5) 精确。⑦ **H 重标定毁 takeoff 相**：v2 H=rest_hold_sprint(12.0)
  =131 改 10.24-m 解 → release 早 19-f → 第 11 箭 takeoff 早 15-f → 龙
  ambient 1-draw/frame 流相位漂 15-f → lap-crossing roll 值即变（strafe→
  nothing）→ perch1 后调度 RNG 重决 A 钉全废（41 箭只中 30 无 kill）。解 =
  沿用 v2 H131【12.16-m 实测行程 = +1.9-m 过冲 draw 位恰落龙头正下方 0.4-m =
  更好特写；out-walk 恰回 RET' 稳定 0.16-m 漂移环 v2 孪生】。⑧ **单东柱 pass
  吸 orb 不足（西侧）**：磁吸 6(1−d/2.5)² 离 pass 线远即弱 + 磁吸只在玩家
  当前维【travel 后末地冻结】：西侧 2 orb 距单东柱 pass 线 1.5-2.0m，30-f
  pass + 10-f END rest 吸不净 → xp 182 + end_xp 2。解 = L 形 pass（dip 列
  x−0.64 西侧 0.26-m + row z0.8 南角 1.09-m + rest (1.2,0.8)）→ xp 200。
  ⑨ **strafe 瞄玩家 = 流非纯位级**：dragonFlight strafe 相 m_yaw=face player
  + 垂直漂移，strafe 终点依赖玩家位置（v2 东/v3 西镜像）→ perch1 takeoff 后
  orbit re-anchor 角不同 → lap-crossing roll 消费不同 → perch1 后调度 RNG
  重决（perch2 f22485 vs v2 f16815；perch3 即时 15-f 复 perch vs v2 6627-f
  间隙）——**A 钉不可跨版搬运，须逐轮 probe 重测**（v2 p1a 战役孪生）。
  **门臂（门 258 全绿）**：3048（re-pin 净零）+ S2 双臂 save RAW A==B EXACT 5319 B
  ef06b977 + pacing 六向 RAW 恒等（主会话 S2×2/D/P + 子 agent A/B 同 hash）+
  canary 4 跨树 save RAW EXACT ×4【零 sim 结构免疫】+ S1 双锚 EXACT【game f60
  跨树 = 影子结构冷（无 mob 第一人称）/ title 249750 B vs 后再生锚 = 龙悬空影
  出窗】+ **影子视觉臂 f645**（guide_regen 坠落中 y56.75：新≠旧 2759 px = U 形
  带【新地面影 54.01 主带 2637 + 旧脚位影 56.01 缘带 122——身体/世界像素零差
  = 仅影子动】）+ 全景再生 ×2 恒等 2677639 B【delta 428 px = 恰 tile 6 龙悬空
  影 quad 移除，45 高 > 16 深 = 无新影】+ 空闲 1395 零静帧（max identical
  run 1）+ perf A/B 同档【双轮反序 = 漂移带交错 + changesApplied 逐位 + 终档
  savenorm EXACT ×2——mobs off perf config = 扫描结构性缺席实证】+ 满弓正面
  特写 ×3【probe yaw 1.58-1.75 几何定案：龙头 -X = 玩家 -X 侧正脸】。
- **--panorama 生成器堆越界批 PITS 496（门 257 门内捕获，12-14）**——
  496 **全景生成器两处 OOB（ASan 定案 + 既有潜崩实证）**：① **netAddPlayer 的 m_remoteFrameMax off-by-one（v3.47 起潜伏）**：solo init 的 m_remoteFrameMax = 空（size 0，assign 只在 net host/client 路径），其余 per-player 向量 size 1（player 0）——netAddPlayer(slot) 的 while 循环按 **m_players** 终止，循环内 `if (m_remoteFrameMax.size() < slot+1) push_back(0)` 只长 1 格（size 0→1），随后 `m_remoteFrameMax[slot] = joinFrame`（slot 1）= **4 字节写越过 4 字节区尾**（ASan 首报）——v3.47 全景引入 netAddPlayer(1) staged Steve 起即越界，堆 padding 吸收至 v3.52/53 堆布局漂移后引爆（double free or corruption 延迟形）；修 = 该向量单独 while-fill 至 slot+1（无条件补足，初尺寸任意）。② **WM 平铺漂移打穿 stitch（PITS 424④ 族的全景面）**：全景窗 640×360 可缩放 = 桌面 WM 暖机 ~2-min 期间自动平铺改 1440×1200 → readFrontBuffer 按 `m_window.width()` 实读 1440×1200 → tile.width 破 stitch 的 kPanoramaViewWidth 640 假设 → memcpy 源 6.9-MB 区尾 OOB（ASan 二报）；入口的形状检查拦不住**中途漂移**（检查在暖机前）。修 = 双 belt：a) 全景窗 `window.resizable false`（S1 config 钉几何的同款结构修——Window 注释明写「desktop WMs auto-tile resizable windows」）b) stitch 前逐 tile 形状断言 = 命名拒收（loudly-fail 纪律，漂移不再静默 OOB）。**门臂**：ASan 双报逐一定案 + 修后 ASan 全景 0 报 + 3048/3048 + 全景 ×2 字节恒等 2677703 B + tile 6 龙暗簇 126→406 px（44 盒模型入菜单背景实证）+ 散差 1087 px = **全景资产自 v3.53.0 worldgen 起过期面**（水下列不雕洞改湖面像素——v3.51 后从未再生成的门盲点，本次一箭双雕：新龙 + 世界同步）+ S1 title 重锚 249750 B ×2【diff 16 px maxΔ11 亚阈值右缘带 = cover-fit 边缘采样，有界断言】。
- **维度章 ⑫④ 末影龙真弓战 + 44 盒 MC 模型批 PITS 495（门 257，12-14）**——
  495 **guide_dragon v2 三十四坑（p1a1→p1a25 探针链 + 44 盒模型面）**：① **bow 手持 LMB = 近战不挖掘**：持弓按 LMB 走 melee 路径对 end_crystal 静默 no-op（无 break 行无日志）——出口晶 2 颗须先 select 切离弓再 LMB 裸手；弓道 48 次 RMB（41 龙 + 4 塔晶 + 3 餐）全片 LMB 仅 3 次（f0 capture/2 出口晶）实证。② **末影人高空瞬移坠落激怒（35% 率，无 eye contact 亦可）**：落伤激怒独立于注视激怒——场景 mobs TRUE 但 543 格 glowstone 光带结构性压制（末影人 spawn_max_light 0），全 7 版 probe 0 enderman 实证；**光带 lattice 化定案**（6-m 行距 z−3/−5/−7/−9 + x17 列 + 四角 ±45 列：spawn 环 4-6-m 每格距行 ≤2-m = light ≥12 SAFE 带——单 trail 线在火球爆后 3 格出现 light-0 洞否决，见④）。③ **opaque 格不存光 = 预挖坑成永久 spawn 穴**：2-deep 预挖（y50/51 air、顶 y52 opaque）坑内 light 0 且 relight 不可达（propagateBFS opaque 跳存）→ 预挖只开 y50/51（坑底 y49 出 spawn 带）+ orb 落区 2 坑柱 (±2,50/51,0) obsidian 填死。④ **blast relight stale + 火球爆部分丢光**：晶爆 r3 的 relight 只首触列，流送光 job 未恰好覆盖的列 stale 至下次流送（火球爆后 (1,53,−9) trail 光 2→0 = spawn）→ 光带 lattice 化（②同定案）= 爆后部分丢失仍 >0。⑤ **y52 预挖开爆前坑 = 步行线穿坑坠落**：预挖 y50/51 only、y52 顶面保持（爆坑 y52 25 格 = 晶爆产物，fill 29 回填）。⑥ **塔柱顶 y59 封低弧**：塔晶低弧仰射被柱顶封——高弧窗仅 3-4.7° 宽（Rh 依赖：T1/T2 pitch 70.4 [窗 68.1–72.8]、T3/T4 72.8 [70.8–74.7]），stance 钉晶 z 中轴（45.437/−44.834，±50.5/−49.5）。⑦ **walk 漂移 0.06–0.76-m 累积**：40-100-m 链式 leg 漂移超 aim 容差 → 全程 measured pin（hhdragon/hhpos 逐拍 re-pin，零手写坐标）。⑧ **look_point 返回落定帧**：shatter_tower 初稿 `f += 25` 丢弃返回值 = release 先于瞄准落定（箭偏）→ release 在返回帧 +25f。⑨ **斜行 = 楼梯**：非轴对齐 leg 子轴损耗 → walk_route 轴对齐顶点（断言非轴拒收）+ 长 leg 8-m 分块（159-f hold 的 11-m REACH 上限）。⑩ **末影人堵路面**（携格/激怒体可无限阻塞 walk 线）= ②光带压制使本 demo 不可达（0 spawn 实证）。⑪ **--explode × --demo rc2**（管理旗互斥）→ 塔晶/出口晶全 demo 内交互破。⑬ **cell [x,x+1) 约定双符号错**：晶盒中心 = cell+0.5；T2/T3 晶 cell z=−50 中心 = −49.5（非 −50.5）——初稿双符号错 = 0.05-m margin 全 miss → stance z 钉晶中轴实测 + 箭 0.25 盒中心线 raycastAabb 无盒扩展。⑭ **spin 与 W 重叠**：spin(3f) 未完即下 leg = 中 spin yaw 60° blip（0.08-m/cycle z 漂）→ spin 在 `g._now()` 显式收口后再 leg。⑮ **grid 锚须终版前缀实测**：16-f 锚移 → 不同流送相位 → 不同 perch 间隙（A2 曾测 20490 vs 定案 16937）→ A1–A4 全在终版前缀（p1a10–13）实测 + A+90 锚（in-walk 起于 check A+75 后 15f 吸收 ±15f 到达误差；growl 只在 check 命中 in-range 时发 = 0 cloud 结构性）。⑯ **饥饿 36-s always-on + starve 20-s**：41-k 帧 demo 耗 ~24 点（非移动门控）→ 面包 ×3 + 间隙餐 ×3（select 3→RMB 100f→select 1）+ 饱和缓冲 12；实测 2 食 1 no-op（预防性间隙餐 = **零受创——hp 20 全程恒定**），终 hunger 18。⑰ **出口 frame 环步上陷阱**：穿环行 leg 自动 step-up 上框顶 → 框顶 y54 无 portal 重叠（严格不等式）无传送 + 框顶 vs orb y53 = 1-m 垂直差且 magnet 仅水平 → xp 0（p1a16/17/20 三版门捕）。⑱ **2.5-m magnet 域 = 内部 + 框环 only**：orb (0.5,53,0.5) 磁圈不覆盖 z−3 行 → 收集须入中心区（㉓ dip 形）。⑲ **walk_leg cursor ≠ rest**：cursor = hold+9f、实际 rest = hold+42f coast → 间隙餐/凝视全部 `g._now()` 重同步 + 显式 margin。⑳ **--probe × --screenshot-every rc2**（probe 不渲染）→ 视觉取证走独立非 probe 跑 + control diff（PITS 411⑥ 族）。㉑ **场景 end 段 strict 形 {blocks,fluids,states} 三键齐**（漏 fluids/states = init 命名拒收 + bisect 臂静默全灭——看日志尾非 grep 计数）。㉒ **rescanEndPortalWorld 环完整不变量**（game_init:2571）：任何 end_portal 格不在完整 12-frame all-eyed 环内 = 载入即孤儿置 air——「拆框格 (±2,53,0) 做 orb 平层」gap 设计 = 环 10/12 → 9 格 portal 全孤儿 air → 出口门静默死亡（无 travel 无报错——save end journal 现形 9 air + 2 fire）；**环 12 完整是硬不变量**。㉓ **orb 落位 = 地面高度函数**：pop 流同（死位/流合同）但弹跳落点随地板变——爆坑版 band 含 8 坑 y50 vs 填塞版 band x−0.9..1.89 z−0.27..1.89 全 y53（p1a22 save 地面真值）；跨场景版 pin 不搬运（PITS 441 续）。㉔ **AABB 部分切片 step-up 拒收**：0.13-m 框格切片 = 面墙楔死（45-f hold 全撞墙）vs 全切片 0.6-m = step-up 成功；静止 straddle = 严格不等式推离无框侧 → 路线在 step 边界保持 AABB 单格内（cell 中心 ±0.2-m 窗，0.5 网格）。㉕ **游戏 yaw = 非包裹弧度**：40-k 帧后 yaw 248.19 rad = 39.7 圈累计（track ±π 包裹；相对键 mod 2π 不变量正确）——误读为「度」= 造出 π/180 幻影「鼠标失效」；探针 yaw 恒按 rad 读，转向诊断看 Δ 非绝对值。㉖ **60-f 倒计时 vs dip 穿越时长**：穿越 <60-f = 出口 step-up 取消倒计时（47-f 穿越零 travel 无报错）→ dip 入口 x−0.9 列（全切片 step-up/down）+ sweep 2.8-m（区内 rest 前 60-f 自然走完；travel f~40315 @ rest (0.75,53,−0.43)）。㉗ **look_point 与 walk-leg hold 帧窗重叠**：凝视转向期 'w' 按住 = 沿转向中 yaw 斜走（p1a22 dip 腿漂落错位）→ 凝视目标与下 leg 走向对齐（orb 凝视偏 z-leg 方向 20°，sweep pre-turn 90° = 镜头自然横摇入 sweep）。㉘ **from-rest 短腿欠交**：模型 3.0-m hold 45f → 实测 0.99-m（受阻）/ 1.0-m → 0.28-m（爬坡）；coast-regime 长链腿准点（15-m→14.99-m）；reanchor 顶点杀游戏 coast 而模型保留 track 速度态 → 短腿 target 留 0.3–0.5-m 过冲裕量 + 落点窗验（㉔ 单格窗）。㉙ **end_portal 中心块 hardness 0 ∧ destroyable false**：LMB 破判定被 destroyable 门 no-op（先于 hardness-0 即破路径）——战斗瞄点纪律三形：f0 起姿朝空旷带 / 出口晶 LMB 以 (±2,54,0) 为瞄点（中心块 3+ 格外射线首命 = 晶非门）/ 弓道全 RMB 零 LMB。㉚ **碰撞盒扩容箭道不变量（44 盒 16×8 的 sim 零触碰证明）**：箭自盒底下方进入（盒底 = 龙 feet = AI 锚点不动，pitch 65° 仰射底面进入点 (4.64,56.47,0.4) 盒内）→ 扩容（仅 x/z/顶面扩）首重叠帧不变 → 全战斗日程（41 箭帧位/takeoff/kill f39549/orb 流）逐位继承 8×4 pin（p1a24 ≡ p1a16 前缀逐位实证）；仅接触面与渲染面重核。㉛ **Mesa 无头 --screenshot-every speed 6 全黑读回竞态**：30-f 边界偶发全黑 22106-B 帧（10/1358 + 8/1358 两批）vs 正常 52-173 KB——先 cmp size 再谈像素 diff；权威 = savenorm + 终帧 RAW（PITS 411⑥ 族扩展：竞态率随负载升）。㉜ **swings = X 轴唯一旋转面**（swingPivot = 盒顶中心，θ=amp·sin(phase)，group 0/1 = 半周）：MC 翼尖 Z 轴折叠不可表达 → 近似 = 翼尖件 X amp 0.75 + group 1 滞后；**双翼同相扇须同 group**（group 0/1 对用 = 反相扭转——旧 8 盒模型 wing_l g0/wing_r g1 即此病态）；扇动相位仅水平位移帧推进（orbit/strafe 扇、perch 悬停衰减回 identity 静止翅——MC 悬停亦扇 = 记偏离，改需 C++ 越「至多 1 诊断面」界）。
- **维度章 ⑫③ 末地传送门批 PITS 494（门 256，12-13/14）**——
  494 **guide_end 三坑（ve_p1→ve_p5 探针链）**：① **D9 晶火头伤区 = 首跑玩家静默死亡（ve_p1 hp0 实证）**：出口晶 (±2,54,0) 上方永火块 (±2,55,0)（game_frame.cpp 晶火 pass，crystal 在场恒写）——踩 x2 框行 z0 格时头入火 20→14 hp，fire 效果**跨维携回主世界烧死**（伤害/死亡转移零 info 日志 = 静默，唯终态 hp pin 抓）；v1 guide_dragon 免疫 = 甲 80% 减伤 + 走 z−2 无火行（v1 珍珠落 (1.89,−4.30) 不经火格）。修 = 跨框走线恒 **z1.5 无火行**（踩 (2,53,1) 无火格，v1 入中心 from-cell 孪生）；纪律 = 末地/下界「晶上永火」格族 = 走线禁区，probe 先核火格集合再排腿（D9 零 churn 面 = 火格不随时间消，位级稳定）。② **step-over 腿悬停卡框缘 = hold 释放于 AABB 0.13-m 跨框瞬间**（ve_p2/p3）：s3 腿目标 z3.5 的 w-hold 在体跨 z4 框行缘 0.13-m 时释放 → 支撑碎片面判定不坠落，整段 admire beat 站框顶 y55（观感「尚可」但非设计位 + 下游 pin 全漂）。修 = step-over 腿目标恒**中走完跨框**（z3.0，v1 入框腿形态——hold 释于框面全支撑内）；纪律 = 跨 1-block 实心墙的腿，释放点须离墙缘 ≥0.3-m 全支撑域，勿以目标点贴缘设计（碎片支撑面 = 引擎不坠落判定面，PITS 467 flush 楔族的面）。③ **未 pin rest 的级联脱轨出平台坠沟（ve_p4 实证 = 全批最险坑）**：s4 腿按模型轨 3.2-m 解 hold，游戏实际 rest 2.6703（漂移 0.53-m）→ hold 中途释于框顶（y55 无重叠 → 传送倒计时不装弹 → 无传送）；下游 camera beat 全在 stranded 态跑（观感正常 = 假绿），prologue 1-m z 腿把玩家推入中心后「西行」腿因游戏 yaw π vs 轨 yaw π/2 相对键错向（PITS 486③ 孪生）变 +z → 穿 portal 区、上 z8 框行、**走出平台缘在自然地形南行 2700-f 坠沟**（终 (7.47,33,44.99) y33 = 平台外自然地形）——rc 0 静默完成，**唯终态 pos pin（≠(0.5,54,0.5)）抓到**；修 = REST_S3 pin 实测 2.6703 + s4 目标 z6.3（hold 含全 step-over）。纪律 = a) 每 step-over/drop 腿后 re-anchor 实测 rest（PITS 493② 同族）b) **相对键走腿的 yaw 前提须 probe 核**（stranded 态 yaw 与轨假设分歧 = 静默错向 45-90°）c) 平台缘外自然地形 = 坠沟域，终态 pin 的 y 断言（y54）是出域唯一哨兵——rc 0 + finished + 观感正常 ≠ 在域。
- **维度章 ⑫① v3 手建传送门重拍批 PITS 493（门 255，12-13）**——
  493 **guide_nether v3 七坑（pn1→pn6 探针链 + 微实验 + hint 批）**：① **底行 ±2 对角瞄被同排已放格遮挡（pn1 f340 实证）**：(5,54)(6,54) 自出生点 (5.5,−2.0) 放置正常（f173 hit 5,53,−4 n010 d2.208 / f260 hit 6,53,−4 n010 d2.424），(7,54) beat 斜瞄（眼 (5.5,55.62,−2.0) → 瞄 (7.5,54,−3.5)）f340 hhaim hit=**6,54,−4 n001** d1.986 = 已放 (6,54,−4) 的 +Z 面 → 邻格 (6,54,−3) 错放帧面南侧 1 格 + (7,54,−4) 永缺 → 右柱后续链建在 z−3 面（3 stray 级联）。根 = 射线 P(t)=(5.5+2t, 55.62−1.62t, −2−1.5t) 跨 z=−3.0 平面于 t=0.667 = (6.83, **54.54**, −3.0)：y54.54 ∈ (6,54,−4) 格内 → 先击其侧面，永不达端点 (7,53,−4) 顶面——设计期验证误设 (6,54,−4) 为 air（v2 场景预置帧与 v3 手建顺序无关 = 验证盲区，PITS 413⑫「行墙挡视线」族的手建延伸）。定案 = **底行每格自其直南站位**（眼 (x+0.5,55.62,−2.0) → 瞄 (x+0.5,54.0,−3.5) 直北：射线 xz 路径恒在目标列，y55 交叉于 z−2.57 = (x,55,−3) air——遮挡结构不可能）；±1 对角（自出生点的 (6,54)/(4,54)）安全 = z=−3.0 交叉落目标列本身（(6.17,54.54,−3.0)/(4.83,54.54,−3.0)），仅 ±2 对角（(7,54)）交叉落邻列 → pn2 起 (7,54) 走 (7.5,−2.0) 站位 f545 hit=7,53,−4 n010 d2.208 ✓。② **step-up 腿 W 释放先于实际到墙 = 无 wish 无抬阶（pn2 s7 实证，架构 §13 机制）**：右爬 z-leg (7.5,−2.5)→(7.5,−3.5) y55，model hold 17f（walk_to 0.66 残差致 track z=−2.5 而实际 −2.0，腿仅解 1.0m）W 释放 f1338；实际 from-rest ramp 慢 25%（f1335 仅 0.64m vs 表值 0.852m@14f——同腿同场景 s4 左爬正常、micro 对照正常，机制未归因，疑键注册/coast 入态，纪律性采用结构定案）→ f~1345 coast 到墙（flush z−2.70/face −3.0）已无 wish → stepUp 门（entity.cpp `m_onGround ∧ |wish|>kStepUpMinWish ∧ FLUSH`）不抬 → 卡墙 (7.73,54,−2.70)（f1350 hhpos），x-leg 沿墙东滑 (8.72,54,−2.70)（f1473），右 perch 未上 → 级联：(5,58) 跳地 no-target（f1473 hit=−）+ 右柱建 z−3 面 3 stray（f1569/f1647/f1730）。micro 证明形（scratch 场景 +1 dirt 1-high + W 35f 长持）：lift@~f13、rest (7.5,55,−3.959) = **长持 = W 必被按住过到墙时刻**。定案 = **step-up 腿恒显式 hold=35 + 腿后 re-anchor 实测 rest**（pn3 右 perch 实测 (8.452113,56,−3.778317) vs model claim (8.5,−3.959)：x −0.05/z +0.18——aim margin ≥0.4 吸收）；纪律 = step-up 腿与 drop 腿（漂移 +0.8m 实测 vs v2 的 +0.36m）是唯二「模型-实际分歧」beat，track 恒被 probe 实测覆盖，永不信 model claim（PITS 487④ honest-track 的 step-up 面）。③ **跳放 apex 时序：look 须 apex 前完成，长射线跳须 standing pre-look（pn1 f1370 族 + 设计期裁决）**：跳窗（眼 >58.2）≈ takeoff f+5..f+27（~22f）与 look 时长重叠——(5,58) beat（右 perch → 左 (4,58) +X 面 3.5m 长射线）若 yaw 预转（Δ1.5708 rad → 0.6s=36f clamp）并 jump-look，landed f+36 > apex f+16，click 在 landed+25 时身体已落地（f+34）= 相机按 apex 眼 58.82 瞄准而实际眼 57.62，射线低 1.2m → no-target 定局。短射线跳（(4,58)/(7,58)：Δyaw=0、Δpitch 0.077 → 9f）天然成立（pn1 f1013 hit 4,57,−4 n010 d1.4346 @y=57.200005 ✓）。定案 = **跳 beat 两段：takeoff 前 standing pre-look**（(5.0,57.55,−3.5)：yaw 预转 + pitch ≈ apex 值 ±0.06）+ takeoff 时 look 只 pitch（9f，f+11 落地）+ **click 钉 apex f+16**（相机精确后 5f；hit 点 (5.0,58.49,−3.5) 离面下缘 0.49）+ 落地 track 回 feet 56；apex 钉 = JUMP_APEX_F 16f（v0²/2g=15.94f 连续式取整）+ JUMP_APEX_H 1.2m（pn1 f903 单点实测 vs 连续式 1.129m——离散 substep +0.07，entity.cpp 注释 ~1.125m 类；15f 粒度 hhpos 无逐帧剖面，单点 + 成功即钉）。④ **(6,58) 陡瞄 = 双平面交点成员约束，no-target 先查支撑存在性（pn3 f1986/f2170）**：(6,58) 经 (5,58,−4) +X 面（平面 x6.0，需 y∈[58,59)∧z∈[−4,−3) 处从 x>6 侧入射）——stance (6.5,54,−2.5) 的射线 x6.0 交叉 (6.0,58.18,−3.44) 与 y58 交叉 (6.08,58,−3.33) 双双落目标列 air → f2170 hit=5,58,−4 **n100** d2.915 ✓（pitch 1.20 < 1.5 钳）。pn3 f1986 同 beat no-target **根非站位** = (5,58) 缺席级联（②根）——射线穿 (6,58,−4) air 目标列后 x5.0 处 (5,58,−4) 未放 = 全程无 solid。纪律 = 陡瞄 beat 的 no-target 先核支撑格 journal 存在性再疑几何（PITS 486② place 链静默门清单的「支撑缺席 = no-target」面）；站位 (6.5,−2.5) 由 s9 drop re-anchor 供数（漂移 >0.15m 即出双交点安全带）。⑤ **建后 beat 的瞄点被自产结构遮挡（pn3 f2964 / pn4 f2694 / pn4 f3669 三案）**：(a) 右脚手架挖自 (6.5,−2.5)：射线 x7 列交叉 y55.6 → 击**已建右柱** (7,55,−4) +Z 面 d0.78 = 48f 裸手擦 obsidian（900f 破的 5%）静默浪费，脚手架未挖；(b) 左脚手架挖自 (4.5,−2.5)（实际 z−2.70 漂移）：z=−3.0 交叉 x4.13 → 击**已建左柱** (4,55,−4) +Z 面 d0.447（同一瞄准在 (3.5,−2.5) 直南列站位 = 交叉落 x3 列空气）；(c) **点火**自 (8.55,−2.70)：z=−3.0 交叉 x7.4 → 击右柱 (7,55,−4) +Z 面 → 邻格 (7,55,−3) 非 strictly-interior → 无激活**静默**（v2 点火几何 (5.5,55,−3.5)→(5,55,−4) interior 的直北射线被整个跳过）。根 = 建造内容改变射线场——设计期验证全在「帧未建」世界（PITS 413⑫ 行的自产墙形）。定案 = (a)(b) 挖掘站位恒脚手架列**直南**（(3.5,−2.5)/(8.5,−2.5)，直北瞄交叉恒落脚手架列）；(c) **点火回 v2 已证出生点站位 (5.5,−2.0)**（直北射线恒 x5.5 列，距柱列 x4/x7 各 0.5m——(8.5,−2.5) 站位的精确位交叉恰 x7.0 **角点 razor**（PITS 481② 浮点 razor 族），0.2m 漂移即 0.4m 错列：交叉点须构造性对齐空气列纵深，非 margin≥0.1 可救）；纪律 = 建后 beat（挖掘/点火/走入）必须在「帧完整 + 柱在位」世界重验射线，设计期 air 假设验证作废。⑥ **交付帧 hint 的截图一帧滞后（hint 批 frame_000030）**：hint f30 事件，交付帧 frame_000030.png 无 hint 文本（frame_000060「建造传送门」渲染正常 = 字形权威终验面，「造」无 ? 回退）。根 = 截图 swap 后读 front（PITS 391② 既有语义）= 上一帧渲染：frame_000030 = f29 渲染（hint 在 f30 injectForFrame 注入）。定案 = hint/文本类交付帧取**事件帧 +30**（≥1 个截图间隔）；帧锁定 S1 锚族无文本事件不受影响。⑦ **磁吸驻留不足 = 终态残留实体（pn3 f~2700 后）**：挖掘后 45f dwell + 立即走开 = item 距 2.7m > 磁吸域 2.5m 释放 → 终态 entities 1（dirt×2 合堆 @ (3.875,54,−3.332)，age 18.9s < 120s 消散线）。根 = 磁吸趋近 6×(1−d/2.5)²（d1.0 → 2.16 m/s²）自 ~1m 全趋近 + 24f swirl ≈ 80-100f > 45f dwell。定案 = 每挖掘对 **150f 驻留**（pn4 实证 dirt×4 全吸 h1、entities 0）；观感 = 玩家看磁吸吸入（非发呆——item 运动 = 世界变化，空闲审计 0 静帧）。
- **维度章 ⑫①⑫② 重拍批 PITS 491–492（门 253/254，12-12）**——
  491 **guide_nether v1 三坑（recon 用户 config 实证 + 走速反解）**：① **门专用 config 掩用户面事故（PITS 489② 族第三案）**：v1 无 mobs pin，门跑用 mobs-off 专用 config 全绿；用户 config（mobs on）实跑 = hoglin f150 入镜 → **f3300 打死 demo 玩家（「被 hoglin 杀死」），70% 尾段 = 死亡屏冻结**——「传送门教程」的玩家被怪打死 = 用户报「内容不准」的实锤之一；修 = dmo `mobs: false` pin（river 先例）+ **S2 臂恒用用户默认 config**（门跑 config 与用户 config 的分歧面 = 拒收/生成/速度族，全须用户面复验）。② **灵魂沙走速 = walk 模型 2.5× 高估**：落点区 biome = soul_sand_valley（表面 y52 灵魂沙 walk_speed_factor 0.4）→ 4.3-b/s 校准的 `_walk_dd` 模型每 2-m 腿实际只走 ~0.8 m → **v1「walk loop」实际 = 4×3-m 原地小圈**（v1 终位 (0.97,53,2.87) = 漂移相消，单看终位不可见；识别 = 30-f 分辨率 hhpos 走速剖面 1.1-1.3 b/s ≈ 0.4×4.3 反解——初判 0.13 b/s 是 10× 换算错，先核单位再下结论）；修 = scene 表层手术（巡视区 y52 → netherrack，266 格 journal；diff-journal 自动剔 37 个 no-op 格 = 存档纪律正确面）+ **纪律 = nether/end 场景 tour 区先探针实测走速再排腿**（overworld 场景 = 平台 netherrack 无此面）。③ **legacy 瞬时 sweep + 无太阳静帧**：v1 下界 2400-f 静帧 + 1000-1200 px 一帧跳扫——下界无昼夜（skyless）= 静止相机 + 静态世界 = 字节恒等静帧（户外「太阳恒动」豁免不适用，静帧 ≤180-f 纪律）→ sweep_gradual 300-f ×4 全缓扫 + 静帧 90-f。
  492 **guide_netherite 五坑（nt_p5→nt_p11 探针链）**：① **D9 容器态 overworld-only = 下界熔炉开不了**（setBlock 单收口 `if (!nether && !end)` 注册 7 族容器/植物/火态，nether/end 段封闭集 {blocks,fluids,states} 无容器槽）：下界 furnace 块**可放置**（块数据维度无关）但态永不注册 → RMB 交互 named no-op（「the furnace's panel is not open」）+ 存档 root `furnaces` 交叉检**只扫 overworld blockEdits**（nether 坐标 entry = 「not a furnace block in the world's block edits」拒收）= 场景也预置不了燃料态；**纪律 = 下界/末地 demo 的容器拍一律 overworld 侧**（② 设计改「下界挖参考 → 返程 → 主世界基地熔炼」= 真实 MC 流，返程本身成教学内容）。② **netherite bootstrap 死锁**：iron 镐 vs ancient_debris = 错误工具 `kWrongToolFactor 0.1`（fast_against 不含 = 4.0×0.1 = 0.4 速度）→ **37.5-s/格 ×4 = 150-s 不可 demo**（4.5-s 与 18-s 两档 hold 零进度实证；对照 netherrack 0.4 硬度 1.5-s 破 = 输入通路无罪，先做同址对照块再怀疑机制）；快工具 = netherite 镐（1.875-s）= 产品自身 = 循环；**修 = 场景已挖参考**（4 矿洞 air journal + 4 矿石 item 预置，16b 范式）。③ **`g.select()` 是 1-based**（mining `select(7) # h6` 先例）：select(5) 选中 h4（debris）非 h5（furnace）→ RMB 放置的是 debris 不是炉——「幽灵块」悬案（f388 hit (12,53,5) + 终档无 furnace + 物品未消耗）= 自己放的 debris 两块（(12,53,5) + (12,54,5) 叠放）；**纪律 = select 参数恒写 1-based 注释（n = h(n-1)）**。④ **author track 与 scene 玩家位必须一致**：Guide(pos=...) 只是 track 初值，实际玩家 = scene 文件 pos/yaw/pitch（nt_p6 整跑无效 = track (12.5,6.5) vs 实际 (13.5,7.5)）；**新 scene 先核 scene 文件 player 字段再写 author**。⑤ **probe 无 mobs pin = nether spawn 入镜**：probe dmo 忘 pin（用户 config mobs on）→ hoglin+zpiglin f420 闯镜 + **mob 站进瞄准线 = LMB 全变攻击**（`targetMobFor` 命中 = resetBreaking + 挥击，挖掘零进度——与②的 18-s 零进度同症异根，对照块实验是鉴别器）；**纪律 = 一切 nether/end probe dmo 显式 pin mobs**。
- **demo 流送悬崖 + 传送帧 stale-ctx 批 PITS 490（12-11 用户实机报障「demo 运行一段时间帧率变慢 / 升空查看时可见范围变大帧率一下掉很多」）**——
  490 **demo 的 pacing 无追帧 + 流送全盘填 = 变卡的结构根（复现 + 定位 + 修）**：① **复现纪律 = 帧锚定截图 mtime 曲线，非标题 FPS**：demo 期 `m_fpsSmoothed` 读的是**录制的 dts**（恒 60 = 假象），真实 fps = `--screenshot-every 300` 的文件名（模拟帧）× mtime（墙钟）差分；宫殿 6× 实测 f0–f6300 = 350–390 sim-fps（达标）→ f6450 = 87 → f6600+ = **9–10（36× 变慢）**，起点与 `Chunk streaming engaged (radius 80 columns)` 行逐毫秒重合。② **触发几何 = 初始盘 ∪ journal 盘的最外格邻格**：scene 形初始盘 = 4×4 demo 区（列 x,z ∈ −2..1，**scene/save 形同样生成**——buildScene 先 fresh 生成后 tryLoadSave 覆写编辑，盘不替换）+ 场景 journal 列；`kStreamTriggerDistance` 1 = 玩家列的正交邻格缺列即 engage；engage 后填**用户 config view_distance（80，cap 64）的全盘 = 12853 列**（gen ~1.6ms/列 + mesh ≤6 + light ~8.4ms/box，4 worker，per-update flush 下限 ~10ms）→ 6× 预算 100ms/6 帧击穿 → pacing 墙钟锚**无追帧**（慢帧只漂移不补偿，既有偏离）= demo 实时被拖长。十支普查（12-11 实机批量）：**六支越界** = palace f~6426（fly-out 过 x16 列 1 缘，终位 (34.5,76,15.8) 列 (2,1)）/ materials f~7283（东行标本床过 x16）/ river f~1350（挖 x17 = 列 1 缘）/ night f~370（kite 腿过 x32 = 列 2 缘——journal 盘外最远一支）/ nether f~715（穿越后首个 W 走腿出 3×3 catch-up 缘）/ dragon ×2（End 入口帧 + 珍珠落点帧，见③）；**四支不越界**（mining/food/regen/house 全 tour 在初始盘内 = 1× 满 30 分钟 59–60 sim-fps 零漂移 = 「其他 demo 也会」实为这六支非普遍）。③ **传送帧 stale-ctx = 错空间幻影盘（真 bug，非 pacing）**：`update()` 头（game_frame.cpp:244）捕获的 `activeCtx` 在传送帧已过期——`travelEnd`/`travelPortal` 在 update 中段（448/453 行）翻 `m_playerDimension` + 换坐标空间，而 538–582 行的 streamChunks/postMesh/postLight/postFluidLight 仍用旧 ctx = **源维度拿目标维度坐标做流送决策**（TEMP 插桩定案：dragon End 入口帧 `player col (2,0) dim=ow loaded=16 n(S,N,E,W)=MMML`——End 落点 (40.5,0.5) 按主世界读 = 块 (32..47,0..15) 在 demo 区外 → 主世界幻影 engage 填 (2,0)±64 的全盘，玩家永不见）；修 = 流送族四调用改**传送后重解析的 `streamCtx`**（244 行捕获保留给 unloadFarColumns = 该帧传送前位置+维度的自洽对），零 format/sim 面（journal 不变 = 幻影列纯生成无编辑；canary 4 无传送位级冷）。dragon 的第二次 engage = 真 Eng 面（入口 3×3 ∪ 珍珠 3×3 ∪ 原环的驻留集对 tour 偏薄——珍珠落 (0,−1) 后走入 arena 中心 (0,0) 触 (0,1) 缺列 `LMLL` 实证；gap cell 不深挖 = pin 正交修复）。④ **修 = dmo world-spec `view_distance` pin（scene 形第 6 可选键）**：strict int **4..64**（设置页 stepper 同域 + kStreamCapRadius 上限），absent = 位级（旧 dmo 全冷），present = **buildScene 前** m_config 单源覆写（seed 采纳 applyDemoArgs 同站——streamRadius 一次性读 + nether/end 双子拷自同 config + fog fill clamp 同源全跟随）；**绝对值覆写 = 「demo 确定性永不骑用户 config」**（mobs pin 纪律）：任意用户 config 下 demo 同节奏同世界态；六支钉 **8**（disk(8)=201 列，fill ≈180 列 ≈ 6× 下 1–2 s，fog rim 128 块 = 内容最远 ~60 块全清晰 + 远景雾收；宫殿终位到宫角列 (−1,−2) 距离 4.2 < R+1=9 = **宫殿永不被卸载**（unload hysteresis R+1）；nether fog 96 / end fog 48 < 128 = pin 对两维雾零触，只 cap 流送）——**pin 单独不够**（门内实证：197 列 fill 8-s 完成后稳态仍 11–12 sim-fps = 成本在 fill 之后，见⑦）。⑤ **dmo 手术两形并存**：committed dmo 有**两种 JSON 形**——C++ 规范形 = `\uXXXX` 转义（json.cpp escapeString，批⑧宫殿）vs python author 形 = raw UTF-8（批⑨–⑪ materials/river/night 的 hint CJK）——`demo_worldspec_patch.py`（demo_fly_patch 孪生：pinned 10-B gzip + level 6/memLevel 8 + sort-keys compact + integral-int notation）的 no-op 字节 parity 必须**按文件检测形**（payload 非 ASCII 字节判 raw），ensure_ascii 选错 = 32-B 漂移当场 FAIL（本门捕获：全 ASCII 假设对 materials 假 parity）。⑦ **流体 churn = 稳态爬行的真根（海下洞穴系统 = 世界生成 artifact；定案 = 水下列不雕洞）**：pin 后稳态 87 ms/update（TEMP-PERF2 分解：update 全在头部 flush，fluid tick 本体 3.2 ms）= worker 池双层饱和（churn 列 → fluid light 队列 + 每 tick re-mesh 恒在飞）。**机制三层定案（TEMP-OSC 逐 tick + TEMP-TRACE 五列逐拍 + TEMP-BAKE 流体前原烘焙剖面）**：a) 原烘焙（seed 123456789 实剖面）= 海平面 **y34**（config seaLevel）的 w8 海柱 + **水下列（h < seaLevel）的海床/海水里被雕出的洞穴**——开敞竖井（(10,58)/(11,59)：海水 w8 直接坐在洞空气 y17-29 上）/ 密封洞柱（(10,59)/(10,60)：草塞 y30 + 洞 y17-29）/ 薄洞片（(9,59)：y29-30）；b) 环 = 海 w8 沿开敞竖井级联下洞（1 格/tick 传送带）→ 洞网 → 薄片 (9,59) 的 w7 池**每 tick 侧渗 w6** 进 (10,59) y29 缺口 → w6 逐格下落到洞底 y17 → 底格被吸收（L=6 < 池 B=7，**孤立**——flip 相位中底格上方恒 air，任何「上方有水=支撑」判定恒不触发）→ 管线永续；散落带（偶/奇 y 的 w6 交替）= **管线在途态**（6 格在途 × 12 格行程），全盘普查 1159 列 / 6830 水格 / 稳态 257 格/tick；c) 「2 态 flip」的早期读法（隔层 air 阶梯 = worldgen 烘焙）= 误——烘焙是实心洞+实心海柱，散落带纯是流体动力学产物。**四方案全否决（门内实证）**：v1 整列抽干（海级联回填，振荡重现于新水态——吸引子 = 几何+供能，非水态）/ v2 通风口塞（光/网格双门生效：flush 92→10 ms，但流体 tick 本体 + 谓词扫描在 6× 的 16.7 ms/6 帧预算下仍 25% 慢——churn 本身即超预算）/ v3 口部墙（墙集必须 = 全供水路径：v3.1 全水柱墙后 57 格残留在**新的**位点，全盘普查证系统跨全 197 列盘 = 6830 格 mega-wall 不可行且纯内容 hack 不修活世界）/ 流体规则 L<B 支撑修（对 flip 恒不触发 + 去吸收引入悬崖薄膜栈无界生长风险【FLUID-1 立吸收的理据】——已回退）。**定案修 = `caveCarvesCell` 水下列早退（height < seaLevel → false，spawn-clear 同形逐列谓词）**：水下列烘焙 = 实心地形 + 海上 w8 = 平衡态（静态），海下洞穴系统不存在 = 管线失去几何，churn 257 → **31 格/tick**（海平面带 y30-36 的海岸薄膜类 = KNOWN_ISSUES 早已接受的「站流水瀑布」——非缺陷但**成本未封顶**）；干列（h ≥ seaLevel）位级 legacy（guard 不触发）。**第四层（薄膜 worker 积压 = 残余悬崖）**：薄膜列相邻 = lightRegionsIndependent 恒失败 → 8.4 ms/box 的光作业**串行链** + 每 tick re-mesh → 顶部 flush 等待 50–64 ms/update（TEMP 分解：禁光作业 89.7 s → 35.7 s、再禁 re-mesh 后平线——99.11 只搬了主线程计算、没封顶 worker 积压的等待面，本门推翻其「有界成本」实证）；**修 = churn-steady 记忆门**（World 上一 tick 改格集：period-1 自颤格——hhfluid 33/33 样本全变证——的**光入队 + setFluid 标脏双跳** = ≤1 tick 相位滞后的有界偏离【首触/灌注前沿/收敛末格/游戏代码 setFluid（inFluidTick false）全照常，setBlock 自愈合同双门前例】；零 sim = 流体态位级不变 = savenorm 位级不变，nether/end 同款双消费点，no-churn 世界记忆空 = 位级冷）。**门内判决链**：wall 场景 vs committed 场景 A/B（wall 的 2697 格在 no-cave 世界 = no-op = 场景差异假说排除）→ 逐节 TEMP-PERF2（drain 58 ms = 唯一大头）→ 环境变量 bisect（禁光/禁网格二分）→ 记忆门后 palace 全片 19.4 s（397 sim-fps 均值，越界后中位 215，仅填盘瞬态一次 68）。**活世界受益 = 用户报障的实形**（其海岸探索的 vd80 全盘跑同一管线，demo 只是首个实例）。**测试重钉族（世界生成 = sim 面，bump 协议见阶段文档 ⑫）**：矿脉计数（水下深石不再被雕 = 靶格增：coal 3356→3380 / iron 1631→1649 / gravel 1015→1017 / diamond 96 不变）；cave probe 精确钉（96×96 seed1 final 10296/17 组件/4 小格/p50 419，legacy 15847/33/23/45；seed9 final 15529/8/0/870；seed42 final 17028/9/3/359；聚合 final 42853/1044777 = 4.10% 在带）+ **smallCells 方向钉 per-seed → 聚合（7 < 101）**【水下洞是干洞组件的 26-邻「胶」，去胶 = 干洞系碎裂（seed9 legacy 组件 25→40），per-seed 方向不再恒成立——设计性质按世界级聚合执法，密度带纪律孪生】+ 32×32 小样密度 4.05%→3.18%（floor 0.04→0.03，96×96 聚合 = 权威）；身份测试 {4,0,0}（全水下 = guard 区 0 雕，对噪声无钉价值）→ 探针验证全干 {4,0,5}（carved 212）+ 专用 guard 节（湿 chunk {5,0,4} 223 水下列：band 全 y 谓词 false + 地形格非 air）；P90 熔岩溢出（排水 detour 的水下段移除：total 707→553 / late 273→222 / churn 3→2，**终局普查 basin 18 / buried 260 / overflow 72 全不变** = 湖契约完整）。**双门保留为防御层**（`fluidDeepLightNoop` 共享谓词：上方累计衰减（**自格向上早停**——v1 自顶向下 127 格/格 = 70k 读/tick 门内捕获 → ~10 读；LGT-2 统一式 max(1,opacity) 保守化）≥15 ⇒ 该格及以下 sky 两态皆 0 + 水非发光 + 垂直 ±15 发光带（带外交深发光 = 记档残差）——门 A = fluid light 队列 / 门 B = setFluid 标脏（overworld only：nether 发光熔岩 / End 无流体 = 未绑位级 legacy）；**谓词 v1 缺陷**：查「当前态是水」（air 相位 code==0 ⇒ 全拒门空转，TEMP-PRED 定案）⇒ 改「当前非方块（air/水皆可）+ 几何判」；no-churn 世界位级冷（不触发 = legacy 路径）= 活玩深水 churn（玩家自挖深沟）的 worker 工减免面；nether 免（熔岩海全源静态）/ dragon 免（End 无流体 + ③ 修后无幻影盘）。⑧ **双窗互杀复犯**：verify 批量跑中另开 probe 窗 = WM 二窗互杀把批量脚本连窝端（PITS 428① 续篇）——**测量批量期间禁开第二窗**（probe 排批后跑）；另 pkill/ps-grep 自杀族两连（模式串出现在自身命令行）= 杀进程用 `[x]` 转义 + 先验目标集。
- **宫殿批 PITS 465–476（门 247，12-01/03，guide_palace 全修重拍 + 节奏族）**——
  465 **墙顶角塔挡环线 = pass-first-place-later**：四角 t3/t4 立于角格墙顶 = 环线必经通路（1.8m 身 vs 2m 塔 vs 1m 角顶面几何不可穿越）；先放塔后过角 = 北走撞 NW 塔坠地 2m（pv10 实证）；修 = 过角后 1.3-3m 座位绝对瞄回角顶（180° one-off 先例），SE 例外 = 走落前座位 place_ahead。
  466 **place_ahead 座位须按实测 ramp 过冲后移**：walk_leg 末腿释放滑行 0.3-0.75m（fps 相关）——SE 角座位 −2.5 设计 +0.75 过冲 = 站角顶面上方 = t4 瞄点入自身脚格 player-overlap 拒收；座位目标 = 设计位 + 实测过冲。
  467 **走线离墙面 <0.4m = 1mm flush 楔死族**：体宽 0.6 + 走线离面 0.3 = 体后缘贴面；垂直漂移 ±0.001-0.05m 任意向 = 1mm 重叠 = 135f 静默楔死（pv13：S1 接近 walk 卡已放门的 x slab 1mm 缝 + 返回 walk 同楔 t2 面 + 飞行期 6.6m 丢失）；纪律 = 墙边走线 ≥0.5m 离面（门线 z0.5→1.0 后全绿）。
  468 **click hold=4 默认 = creative 即挖穿 4 格**：1f active 1 格 ×4 = 射线穿透 4 连破（pv11：S1 挖净 + 后透 3 格平台地面误破）；净 0 挖 = hold=1（RMB 放置无此坑）。
  469 **fall 漂移 = 纯朝面弱转向，非 ±1m 随机**：2m 走落水平漂移 = 坠前速度 × kAirSteerRate 2.0 爬坡——朝东走落 z 漂移 = 0.00 恒等（pv13 实证），朝西南 = 1.7m（v6b）；落点 pin = 座位 + 朝面漂移实测，勿估计 ±1m。
  470 **walk_to 尾 rem 0.4-0.66m = _walk_hold_for assert**：maxd=2.0 chunk 尾段落入不可表达带（ENT-7 最短可解腿 = 8f 的入速函数）author 期炸（"0.41 m not reachable"）；走线目标按 2.0 整 chunk + 尾 ≥0.66m 规划（或 pin 对齐 rem 2.0）。
  471 **dmo 的 dt = 模拟时间步，非纯 pacing 元数据（120fps 烘进否决实证）**：schema 对 dts 无下限（finite ∧ ≥0 ∧ ≤0.25，1/120 过解析）但 update(dt) 把 dmo dt 喂移动积分（x += v·dt：每帧步行距离 ∝ dt）+ real-dt 面；dt 1/60→1/120 = 首分叉 f960（P0 首腿 0.057 vs 0.197m = (1/2)² ramp 形）+ 1206/1270 帧位姿异 + 门 0/4 + 流体 journal 18 vs 10670 + save 9195 vs 50096 B（120fps 两发之间 SAVE RAW EXACT = 自身确定，与 60fps 不同）；kDemoAuthorDt = 1/60 是作者约定非装饰，"烘 N fps + sim 位级不变"仅对 N=60 成立；位级安全变速面 = speed 字段/--demo-speed（pacing-only）。
  472 **strict 闭集键检查 vs 裸 memberCount**：加第 2 个可选键（growth_speed→+speed）后 {type,name,growth_speed,bogus} = 4 键 ≤4 静默通过（未知键无消费方 = 数据静默丢失）——既有 4 键 bogus 拒收测试当场抓出；修 = 逐键闭集迭代（Json::members() 全键 ∈ 词表，未知键点名）；strict 形加可选键必改计数检为闭集检。
  473 **笔记本门窗口墙钟 ≠ 计算时间（睡眠/节流）**：19339f probe（同类 9s）墙钟 5h 仍在 69%（睡眠 + 日间负载 + 持续负载节流 0.47→62ms/帧）；帧进度唯一权威（hhpos 计数 + 末帧号），勿按墙钟判挂死；短 burst（≤1min）与持续 run 的机速差 100×（2115f/s vs 16f/s）= 热态振荡，墙钟表须注明窗口长度。
  474 **N 捆绑 pacing 三处结构纪律**：①render/swap 移到每 N 帧的条件 = `(m_demoFrame+1)%bundle==0 || 末帧恒 render`（漏末帧 = 终帧黑/旧画面）；②pacing 公式 target = anchor + completed/speed 零改即自动正确（completed 每 cycle 进 N×dt ⇒ 快机名义封顶、慢机渲染上限，天然双态）——勿按 cycle 另设节拍（双计时源 desync 族）；③0.5× render-hold 与 bundle 结构正交（hold 只在 speed=0.5 ⟺ bundle=1 ⟺ 每帧 render：安全是构造性的）。screenshot-every 在 bundle 档 = "≤N 帧后"（render-only 门工具面，注释如实化）。
  475 **触摸板手势去抖的基准面**：滚轮突发（3-10 button4/5 聚 1-2 sim 帧）"每事件一档"= 一划跳 3-10 档；去抖窗基准必须 = sim 帧（门 242 双击窗同款纪律：观众路径的帧计数器，墙钟/事件时间戳均禁）；决策抽纯函数 demoWheelStepAllowed(frame, last) = 单测孪生（不跑游戏即可钉：5 事件/2 帧 = 恰 1 档、10 帧间隔 = 2 档）；只修观众变速消费点（全局 Input wheelDelta/热栏/面板/net FrameState wheel 位零触碰——观众通道 sim 不可见，canary 位级冷）。
  476 **v6h S1 挖净的时间相关异常（呈现修恢复轮项）——路径随 v2 重设计移除（12-03 门 248 裁定）**：同一帧同一状态（pose/yaw/pitch/hit 逐字节同：hit=0,54,-1 n010 d=1.623104），LMB hold=1 命中 S1 顶面但 break 未执行（S1 存活 = 终态 stray (0,54,-1)）——唯一变量 = 场景起始 time（pv14 = 0.25 夜态成功 vs p17A = 0.68 晨态失败）⇒ creative instant-mine 的断块执行存在时间相关门（光照/昼夜 face 嫌疑）；**v2 保底路 demo（7572f，37 块 door/glass/eave，零挖掘拍）不含该路径 = 异常面移除**；v6h 旧内容（17899f）若日后重拍仍须先查此项。
  477 **judge stable segment（≥45f）会吞短 hold 的位移 = rest 误认 0.456-m 族（门 248 pv2p→pv2q2 实证）**：pv2p 的「fall rest (5.173,62,-8.82)」实为 fall 后 8-f 北走（0.456-m）的 post-walk 位——walk 前 dwell 仅 20f < 45f 阈值，segment 窗口把 fall rest 与 post-walk rest 合并，采样漏 8-f 位移 → 真 fall rest = -8.3647（pv2q2/pv2r 逐字复现）；据此误认做的全部 pin/aim 下游偏 0.456-m（line B z-walk 目标错位 → 踩上檐口）。**纪律**：与 dwell 相邻的短 hold（≤16-f）的 rest 必须取 hhpos/hhaim 逐帧值或 dmo 事件表定界，stable segment 边界 ≠ hold 边界；probe 后先核「segment 起帧 vs dmo hold 帧」再信 rest 值。
  478 **走线邻已放 1-m 行 = 强制 step-up 或楔死，aim 必须按踩上后的 eye 重算（门 248 ridge 族根）**：体 0.6×1.8 vs y63 檐口行（1-m 格）：rest z 落入行 z 带 ±0.3 内 = 体-格真重叠（非浮点缝）→ 行走中 step-up 踩上檐顶（feet y64）；为踩上前的 rest 高度（eye y64.62）authored 的 ridge aim 从踩上后 eye（y65.62）发射 = 交叉点平移 → 打 z-7 檐顶面出 stray gold (x,64,-7) ×4（pv2q3 实证）；且 z-7 檐行 = y63 实体墙：line A（z-8.36）南行 0.46-m 即入行带 = 踩上不可避——**ridge（y64,z-6）从檐行南侧 walk 位几何不可达，只有 flight hover（y56-58 侧位 2-m）或北侧越顶可行**（v1 设计正确，v2 round-7「檐上走」简化 = 结构性不可行，保底路 scene 预建裁定）。
  479 **flight 位移 = 三因子 lottery（ramp 消费 + cruise + release coast 1.75-m），短腿 <2-m 不可单 hold 定长（门 248 支线定案 = (b) 物理路）**：hold = d/FLY×60 + RAMP 13-f：1.5-m 腿（13-f hold）= 全 ramp ≈ 0-0.5-m 无 cruise；release coast ≈ 15-f × 0.1187 = 1.75-m 沿航向（pv2o 70-f → 7.00-m 无 coast vs 71-f → 8.75-m 带 coast = 1-f hold 差翻转 1.75-m，coast 窗与 hold 长度对齐相关非 dmo 帧相关）；**上游审计 = dmo 无罪**：40/40 hold 的 key_down@A / key_up@U 与 timeline 逐帧精确一致（author 展开零 bug）→ 偏差全部 = 引擎物理（from-rest ramp / step-up / coast）× 模型误差（±0.4-1.2-m）。**纪律**：位移敏感的 leg 须 probe 实测 rest 后 re-pin（同 dmo 前缀 = 同 rest 收敛保证）；不可实测的 leg 只可落在 ≥2-m 鲁棒带（如 courtyard 着陆域）或 scene 预建兜底。
  480 **行走正交腿干扰 = 上腿 coast（~40-f / 1.5-m）吞下腿 ramp+cruise（mm2a 实证：110-f z 腿只走 3.4-m）**：walk 释放后惯性滑行 ~40-f（比 flight 的 15-f 更长），与下一正交腿的启动重叠 = 对角减速消费预算；**纪律 = 腿间 drain ≥35-f + 长腿分段 ≤3.5-m**（rest_hold_walk 标定域 ≤3-m 孪生，段间 gap 10-f）；同向连续腿 coast 相加 = 吸收进段距（宫殿 16-f 步 0.989-m 先例）。
  481 **斜 pitch 行走减速 ×cos(pitch) + 绕行 via 的 0.0001-m 浮点贴墙（mm2a/mm2b 双实证）**：① 挖掘瞄点 pitch −66° 后不摆平直接走 = 水平速度 ×cos(−66°) = 0.41（引擎 wish = 相机全向含 pitch）→ 走位前 |pitch| > 0.25 必先 level（眼高 5-m 前视点）；② 绕行 via x10.7 设计余量 0.2-m，实测 rest x10.700079 → 体 max x 11.000079 > 11.0 = **0.000079-m 浮点重叠**触发严格不等式碰撞 = z 腿贴墙停（PITS 478 浮点族续篇）→ via 余量 ≥0.2-m 须对 rest 漂移后仍成立（10.5 / 18.3）；③ 长 leg 86-f → 0.7-m 死走 = 键注册抖动族（PITS 388②）在 author 侧的形（look 事件与键 down 同窗）→ 分段 + gap。
  482 **demo_author.pick_up_walk = 死码（walk_dir 不存在 AttributeError）+ 字形核证脚本须锚点自检**：① pick_up_walk 引用已删的 walk_dir = 旧 build_guide_materials.py 不可再跑（committed dmo 不受影响）——磁吸改用静止 dwell 45-f（1.3-m 站位 < 2.5-m 域）；删函数归用户裁（共享工具面）；② round-8 的字形「全 OK」误报 = 提取 regex 错（kCjkGlyphs[471] 声明形非 kCjkGlyphs = 形）→ 核证脚本必须先验已知锚点（停 0x505C / 暂 0x6682 / 炸 0x70B8 / 戏 0x620F 必 IN）再判缺字；materials 8 条 hint 终措辞 = 采一株/采木/取块/取纯白/镐挖铁块/取白色/石发光/收集成了（花/田/森/林/沙/漠/雪/羊/毛/墙 全缺 = fail-fast 首拒 花 U+82B1 实证）。
  483 **无 journal 条目 = worldgen 默认 ≠ air：demo 走道必须显式 air carve（门 249 mm2c 定案）**：场景 journal 只记编辑过的格；无条目格 = 新世界的 worldgen 自然地形（seed 123456789 的台面顶 y53 之上残留 1-m 自然凸起 (11,54,-12) / z-8 行 x6..9,x16 等）= 看不见的 1-m 墙——mm2c 的「东腿死走 86-f → 0.7-m」= 插桩实证（W=1 held + yaw E 无碰撞对象却 x=10.700000 硬停 = 体 max x 11.0 贴凸起西面），全部「键死/走死」嫌疑归零（dmo 审计 75/75 键帧净 + 引擎 held 态无过期机制 = 上游无罪）；**纪律 = 场景 gen 脚本把 demo 走道区（x-leg/z-leg 走廊 ± coast 带）显式 carve air**（gen_materials_v2_scene v2.1.1：x3..27 × z-17..-1 × y54..56 非 spec 格 = air 条目，墙/床排除）——「场景 = 完整参考」必须含「可走的参考」；judge 的 STRUCTURE 面须对 carve 区豁免（air 条目 vs save 无条目 = 正常，PITS 476 的假阳族）。
  484 **挖掘时长 = 1.5 × hardness / 有效速度，错工具 ×0.1（kWrongToolFactor）= 10 倍慢（门 249 mm2c 定案）**：木镐 break_speed 2.0：fast_against 族（stone/cobble/煤铁金钻石矿/glowstone/sandstone）×2.0 = 4.0；其余（wood H2.0 / cactus H0.4 / snow H0.1 / wool H0.8）= 2.0×0.1 = 0.2 → 木 = 15-s / 羊毛 = 6-s（镐挖木 = 全游戏最慢组合之一）；**教学正解 = 裸手挖非 fast 族 + 镐只挖 fast 族**（木 3-s / 仙人掌 0.6-s / 雪 0.15-s / 铁 1.125-s / 羊毛 1.2-s / 荧石 0.1125-s）；mm2c 的 82-f 木/仙人掌 hold 全失败 = 时长按 2.0 速误算 2 倍 + 选错工具；hold = 时长 + 15-f margin（< 下一格破时：石 33.75-f 镐 / 135-f 裸手 = 无连破）；select 序列 = 挖掘选槽（h0 镐 / h1 空 = 裸手）与上墙选槽（h1 = 拾取恒落首空格）解耦。
  485 **author 侧五坑（门 249 mm2d/mm2e 定案）**：① **wleg「诚实 track 重同步循环」= 证伪（mm2e 全红根）**：walk_leg 的诚实 track（da ±0.04-0.06-m + dp 垂直漂移 + at() 惰性 coast）与本地 cur 重同步的「每轮 while abs(目标−诚实) > 0.25」循环 = rest 系统性移位 0.1-0.48-m（L2 mine rest 11.176 vs 旧 wleg 10.700）→ 旧 re-pin 全 stale → 双杀：a) **挖掘 aim 的 5.6× 放大**——瞄点 (xb+0.5, 54.3, zb+1.0) 在眼位前仅 dz 0.23-m（stance zb+1.3 贴床），站姿 z 漂 0.07-m = 命中点 y 漂 0.40-m → 床底沿 y54.0 之下 = 打 y53 地表石（hhaim 权威实证：mm2e L1 hit (9,53,−14) d1.80 vs mm2d L1 hit (9,54,−15) d1.115 床面——同瞄点不同 pin）；b) **西廊 via 10.5 的 0.2-m 余量被 x 漂 0.48-m 吃掉** → 全部 7 条上墙 z 腿在墙列 x11 贴 z−8.3 停（hhaim 全 hit=− 超 reach）→ 0 上墙。旧 wleg（cur=tgt 累加 + 无重同步）+ re-pin 收敛环（同 route 同 pin → 同 rest → aim 精确，PITS 479 带）= 已证系统（mm2c→mm2d 5/7 破 3 上墙）；其唯一炸点 = 微 chunk（residual <0.12-m）的零长断言（L5 mount z 腿 3.5+3.5+0.1 实证）→ **终定 = 旧 wleg 原样 + 绕行行选 −12.2（7.0/6.9-m 整 chunk，消 0.143/0.1 微残差）+ 收敛环照旧**；另 at() 惰性 coast 只在下一条 walk_leg 入口推进 = 分段间漂移的既有设计面（非 bug，pin 收敛吸收）。② **Guide.at() 返回 self（链式形）**：`f = g.at(f)` 把帧变量变 Guide 对象 → 下游 int() TypeError（同轮捕获）；帧推进调用一律不接返回值。③ **RMB place = wasPressed 边沿**：hold=3-f 仍恰 1 次放置（1-f tap 的键注册抖动族 PITS 388② → 上墙 hold=3）；**墙 +Z 面 place aim 的 x/y 双敏感**：hit = eye + (aim−eye)×~1.55（槽后 1-m 的墙面）→ 单条长收口腿的 coast 0.2-0.35-m 漂移 = hit 列 ±1 格（mm2d L2 实证：hit = 已放的 allium 格 (11,55,−7) d0.776 → 放置目标 (11,55,−6) 与体 AABB 重叠 = **拒绝**【mm2d 新面：放块撞自身 = MC 同语义】→ wood 留 h1 → L3 磁吸落 h2 → L3 上墙 select 2 取的是 h1 的 wood → wood 上到槽 3（judge 实证）= **选槽必须跟磁吸落位走**（h1 被占 = 样本进 h2+，select 恒 2 只在「上墙即空」假设下成立——本支 7 循环 h1 恒被上一轮未清样本占用时全错）；修 = 二段收口（中点 + 末 0.5-m 腿，coast 0.1 = L1 实测 10.899 vs 11 模式）+ aim (xs+0.3, 55.3, −7.0)（hit 居中 (xs+0.53, 55.69)：列余量 0.38+ / 行余量 0.31）+ 挖掘 aim y 54.3→54.5（床面中心，底沿余量 0.3→0.5）。④ **via 统一走西廊 x10.5**（墙 x11 的 0.2-m 余量对 rest 漂移后仍成立 = PITS 481② 纪律）：东 via 18.3 的 x-leg 欠冲 0.27-m（coast 模型）→ 体 x[17.73,18.33] 入墙列 x17 → z-leg 贴 z-8.3 停 = mm2d 四实证（L4 mount f6435 / L5 mount f7995 / L7 mount f9435 / 结尾 f11025）+ 下游 L6/L7 全几何腐蚀（站姿偏 3-m → pin≠actual 的 aim 射线偏转 → 平台格 (19,53,−16) 误破 + 掉落未收——mm2d 的 L6/L7 = 走位腐蚀面非 aim 面：hhaim 权威 hit (19,53,−16) 沙 d1.77 / (21,53,−18) 沙 d1.77）。⑤ **aerial 升空 = SURVIVAL 支结构性不可达**：宫殿的 space 300-f 恒速升 20-m = CREATIVE 双击 Space 飞行域（0.06664-m/f = 飞速，非跳速）；SURVIVAL 场景 space = 跳 1.25-m，author 的 g.y=74 纯 track 传送 = 实际玩家 y54 + look 按 track 眼位算 = −54° 平视看地（mm2d 实证 pos y54.000000 / pitch −0.9467）→ **用户裁 = 砍 aerial**（结尾降 = 完工墙第三人称缓巡 + 近景静止 5-s + 提示；螺旋台阶留日后选项不实施——不为 2-min 教学支付 CREATIVE 驯化成本，P0 开场全貌已给全景）+ **开场 P0 环扫/走位全砍 = 静止 60-f 全貌**（12-04 观看反馈裁：初始姿 (15.5,54,−1.5) yaw 0 pitch −0.1 = 床排 13-m 正面 + 墙 6.5-m 同框，零运动零走位）。
  486 **materials v2 循环四门（门 249 mm2f→mm2j 定案）**：① **iron_ore drops = iron_ingot（material 无块形）= 挖掘→上墙规格矛盾**：生存拿不到 iron_ore 块物品（仅 creative）→ 铁床的「破 1 件上墙」结构性不可达；**用户裁 (c) 合并案**（(a) 空槽 / (b) 热栏预置均否因）：场景手术 slot 5 (15,55,−7) 预置 iron_ore 块（scene v2.2 md5 1c0bcfe6 重钉幂等 ×2）+ demo L5 = 镐挖铁床（工具课保住）+ 磁吸 ingot + 走到槽 5 前手持 ingot 展示 ~30-f（不放置无 RMB）+ 教学点 = 墙上 ore 块与手持 ingot 并排「矿石变锭」；judge want 集含预置槽 5（终态 7/7 视觉完整 = 6 放置 + 1 预置参照）+ inventory 断言 iron_ingot≥1。② **pickup 恒落首空槽 = mount 选槽必须跟落位**：h1 被 ingot 占（不可放置留 h1）→ 后续样本落 h2/h3：select 恒 '2' = 恒取 h1（mm2g 4/7 根：L5 取 ingot = material 静默 no-op / L6-L7 取错项）；动态表 L1-4 '2' / L6 '3' / L7 '3'（L7 首空 = h2【L6 已放置清空】非 h3——mm2i 的 '4' 选空槽 = placeBlock stack.empty() 静默 return【no-target 门之前的 silent 族：零日志 + hhaim hit 完美但 place 不执行 = 选索引唯一嫌疑面】）；**place 链的静默门清单 = stack.empty / item.type≠Block / no-target 后的各 gate（slab/crystal/reach/overlap）——demo 放置 beat 失败先查手持物与选中索引再查几何**。③ **walk_leg 转向 = 2-rad/s clamp 0.6-s = 至多 1.2-rad**：Δ>1.2（上一 look 的 yaw → 腿 face）= 按键时实际朝向未转完 → w/s/a/d 相对键解出**错误方向**（x 腿的 'w' 在 yaw 偏 1.6-rad 时 = 'd' 向 = 东走）→ mm2f L6 mount 的 x 腿向东 1.4-m（track/actual 7.8-m 分叉 → 下游 z−8.3 卡墙族全级联）；**纪律 = face_to 拆分预转：Δ>1.1-rad 先发 ≤1.1-rad 的中间 look（0.55-s 未钳）逐段到面再发腿**（wleg 每轴首步）。④ **save 省略 air 格 = judge「missing」= air = 已破**：bed/slot/走道 air 格全无 journal 条目（air = 哨兵 P3 的落盘面）——mm2_judge 初稿 bed 面 `got=='air'` = 全破亦恒 FAIL 假阴（修 = `in ('air','missing')`，mm2j 首绿被 judge 自身挡一轮）；结构 damage 面 `sv.get(c,'air')=='air'` 天然兼容。⑤ **挖掘 stance zb+1.4 + 瞄点 ON 面（t≈1 = 漂移 1×）+ z 末段 0.5-m 收口 + 床列 flush stop**：mm2e 的 zb+1.3 stance = 瞄点 dz 仅 0.23-m = 5.6× 放大（z 漂 0.07-m → 命中 y 漂 0.40-m 穿床底沿打 y53 石）→ zb+1.4（磁吸 1.03-m 在 2.5-m 域内）+ 末段 0.5-m z 收口（漂移 ≤0.15）+ 北漂 = 床列 flush 确定性夹住 zb+1.3（体 z-min = 床 z-max 严格不等式）→ 命中 y ∈ [54.08,54.92] 带保；**via x10.0**（mm2f 的 x10.5 长 x 腿 +0.38-m 过冲 → 体入墙列 x11 → 7 条上墙 z 腿全卡 z−8.3 → x10.0 余量 0.45-m：10.0+0.4+0.3=10.7 < 11.0；bed1 列 x9..10 靠行 z 净空不靠 x 余量）。终态 = mm2j 全绿（7/7 槽 material-exact + 7/7 破 + 零误破零 stray 零实体 + time 逐位 0.6364444444445723 + 3043 不破；13912-f 3.9-min）；三连五向 RAW 字节恒等（A/B/C 6× + D 1× + probe = 6×≡1× 最强形）。⑥ **bookend 精确落位的走腿结构定案（mm2k→mm2o 四轮实测）**：两腿路线（中点 + 末段，GAP+DRAIN 间隔）= 系统过冲 +0.15-m（末腿带残速启动；mm2k 0.5-m 末腿 / mm2n 1.0-m 末腿落位逐字同 15.3565 = 总程决定非末腿长度）；单腿路线 = 系统性欠冲 −0.12-m（mm2j via 族实测）→ **精确落位（±0.05-m 断言带）= 单腿 + 目标偏置 +0.12~0.14-m**（15.64 目标 → 15.528 落位 = +0.028 实证）；hold 分档量化 kink（0.36/0.5/0.82/1.0-m 腿的偏置-落位非线性，两遍拟合斜率 0.45 vs 1.04 矛盾 = 勿用短腿偏置迭代，换结构）。
  487 **river v2 重拍九门（门 250 rv1→rv15 定案）**：① **mk_scene.py 基线输入 .json.gz 漏改面（V3-18 资产随改后的读面遗漏）**：fresh 基线 load 仍明文 json open → UnicodeDecodeError 0x8b 先兆（PITS 386③ gzip 魔数族孪生）——场景资产改扩展名时读面须全量 grep（slotReadPath 两级探测单源）；probe config 重建配方 = committed config + mobs.enabled false（tmpfs 重启清空后 PITS 317 重建面）。② **夜窗 mobs 杀 demo 玩家 = config 域生成 dmo 不可表达**：scene time 0.6 黄昏 → demo 跨夜 0.868，rv1 四僵尸围攻 hp→0 全链脱轨（dmg 行权威）；修 = 新 C++ 面 dmo world-spec `mobs` 严格 bool（scene 形 only / absent = 位级 / present = 会话覆写 m_mobs + nether/end 双子三处 = growth_speed/speed 先例逐字）——内容相位首次带 C++，canary 跨树 RAW EXACT ×4 = absent 位级结构免疫实证；正式门 = 默认 config mobs ON × pin E2E（S2 臂 entities 0）。③ **1-deep 沟水 = 走速非游速**：沟底 y53 + 水面 y54 = 平台顶齐 → 趟水脚恒 y54 = 步行 0.071-m/f（rv12/13 实测）；v1「14-m 252-f」按游速 3.1-b/s 标定 → rv12 18.63-m 过冲 3.7-m 跑出台缘（f7580 x-0.16 实证）；v1 终态 (0.65,54,-6.16) 反解 = 17.85-m/297-f = 走速域（252-f 是名义 hold 非速度证据）——**1-deep 横渡的 hold = 距离/0.071，无 space 跳无 step-out**（水面齐脚 = 零台阶，v1 三腿结构是 2-deep 时代遗产）。④ **honest-track 轴翻转 = 180° 前转 + 反向推进（explicit-hold leg 的 pin 纪律根）**：walk_leg 作者态落点 = _walk_dd 模型距离（非目标）——main 段模型落点 1.35 vs 运行时 1.15（0.2-m 模型误差）跨过下一目标 1.5 → 下一 leg dx 符号翻转 → auto-face 180° 渐变前转（12×3-f 拍 +104.72-px = π rad 实证）+ hold 反向推（1.15→3.08 东推 2-m）；纪律 = **每段 explicit-hold leg 后必须 pin 运行时实测值**（诚实重锚，PITS 440⑧ cursor 落后族的水域孪生）；rv14 起全片 0 翻转（probe 非 OK 行 = 0）。⑤ **canPlaceAt 玩家自重叠静默拒收 = 放置门盲点**：torch stand (14.46,54,-4.05) AABB ∩ 放置格 (14,54,-5) ≠ ∅ → 右键 no-op：hhaim hit 正确（(14,53,-5) n010）但放置不发生 + **库存不变 + 零日志错误行**（rv13 实证）；放置 beat 失败先查站位-放置格 AABB 分离再查 aim（place 链静默门清单 PITS 486② 的自重叠项）；修 = 站位离放置格 ≥1 行（AABB z 分离 0.73-m）。⑥ **顶面中心 aim = 站位无关（放置瞄点的最强形）**：aim 点取放置平面上的格心 (14.5,54.0,-4.5)：眼 55.62 → 交点 t≡1.0 = aim 点恒（与站位无关），格边距四向 0.5-m = 站位 ±0.3-m 漂移全命中；对比侧向 aim (14.5,53.0,-4.6) = 交点 0.382·zs−2.844 站位依赖（rv12 落错行 (14,54,-4) 根 = 站位窗 [-5.38,-3.73] 外）——**可放置格瞄点恒用顶面中心，站行走线自然经过的行**。⑦ **边缘起步效率 53%**：rv9 27-f 边缘起步 = 0.73-m（名义 1.53-m）；WALK_FROM_REST 表下界 8-f = 0.456-m，<20-f 短腿走 ramp 表、表外推不可信（±15-19%）——修 = 拆两腿走全支撑干线（x1 列 + z-5.5 堤岸行）；沟槽行 x2..x9 段 = 西坡级联踩水带（0.056-m/f），任何走线过段 = 降速——**返程路由恒走堤岸行（z-5.5/-6.03 干行）不经沟槽行中段**。⑧ **chunk GAP 边界损失 0.3-0.9-m/边界（不系统）+ longhold 实测 0.068-0.071-m/f**：wleg ≤3.5-m 分块每边界 GAP 10-f + DRAIN 35-f 消耗（PITS 480 族）；>6-m longhold 连续 hold = 巡逻行实测 0.068-m/f（MF_LONG 0.078 表值 = 90-f+ 域上界，按 0.068-0.071 重校准）——hold = 距离/0.068 ± 收口腿。⑨ **probe config vd24 = 迭代面非正式门**：vd80 下 30 块外湖泊流体 churn 拖帧（~4-fps 不可迭代）；vd24 排除 = 17-fps 可迭代（每轮全片 ~5-6-min）；fires[] 全域时 savenorm 与 RAW 同权（本批五向 RAW 恒等 = 最强形）；正式 S2/跨树/canary = 用户默认 config（vd80）——**vd24 绿的 dmo 必须 vd80 复验后才可落树**。
  488 **river 修剪批三门（12-11 rv16→rv24，2:40→2:33 无效时间裁剪）**：① **sweep 游标消耗漏计 = 裁剪链脱轨的结构性根**：`g.sweep_gradual(f, 240, ...)` 的 240-f 鼠标事件占用游标 [f, f+240)——后续 `f += N` 的 N 必须 ≥ 240（sweep 自消耗）+ 留白；rv16 把 sweep 后 `f += 240+300` 裁成 `f += 60` = 走位腿提前 130f 与扫视重叠 → 相机 yaw 与走位互相污染（hhpos/hhaim 对账 = dmo 累计注入 +1.2/2.2 rad 失步）→ 下游站位全漂：pour-E 自重叠静默拒收 / 火把错行 / 玩家坠台（rv16-21 五轮捕获）——**re-pin 永不收敛 = 偏差是结构性的（游标重叠）不是参数性的（pin 误差）**；纪律 = 裁剪任何 beat 先枚举生成事件的帧跨度（sweep/look_gradual/face_gradual/hold 全占游标），`f += N` 必须 ≥ 事件自消耗；对账工具 = dmo mouse 累计 dx × 0.0025 vs hhpos yaw 逐帧（失步起点定位）。② **dip 抽奖 = 临界态物理（穿越时长 vs 下落时长 ±1f）须重构非重锚**：1-m 沟槽行（z-7 行）高速穿越 = 14f 过行 vs 15f 下落的临界态，同 hold 三种落点 regime（z -5.34/-6.48/-6.03）+ 作者 pin 与运行时差 1.5m → aim 偏 1 行 → 链脱轨（rv17-21 捕获，re-pin 永不收敛）；结构解 = **slow-hop 过沟**：8-f 最小跳 ×3（入行/底面/出阶）+ 50-f dwell（下蹲在 dwell 中完成，hop 0.057-m/f 保证 dwell 末已落地）→ 每轮确定性落位；纪律 = 穿越时长与下落时长在 ±1f 的腿 = 临界态——重构为「小跳 + dwell」，勿临界区长 hold（8-f 最短腿可表达带 PITS 470 族）。③ **水池 dent 陷阱 = 池角行高速穿越沉底卡 60f**：池 x18..21 z-13..-10 的 x18 列 z-13/-12 = level 7 痕（舀水后水面 53.875 < 平台顶 54）——x18.5 列高速过这两行 = 入水面凹陷 → 沉底 y53 卡 60f（rv16-18 捕获）；纪律 = 池旁走线先过「列 × 行」干面审计（各列各行水面高度 vs 平台顶），路由恒走干列（x17.76）+ 堤岸列仅过源满级行（z-9）。
  489 **night v2 重拍六坑（门 251 nn1→nn4 + 双 config A/B，5:03→1:20 短夜重拍）**：① **day_length re-anchor 读序 = 先读再改 scale**：config day600 + pin 150 的会话，`setDayLengthSeconds(150)` 之后读 `timeOfDay()` = 场景锚 180-s 按新 scale 读成 0.45（非 0.55）→ 重锚到错 t → 全夜时钟漂 900-f（终帧 t0.9834 = 夜未尽的暗帧非日出；t2 实证）——用户 config（day600）才触发，探针 config（day150）新旧 scale 巧合相等 = 侥幸正确，**TDD 双 config A/B 捕获**；纪律 = 改 scale 面的 re-anchor 一律「旧 scale 读值 → 改 → 新 scale 写回」（读在改前）。② **场景 seed vs 用户 config seed = 用户面拒收**：v1 night 场景 seed 7（spawn pin 猎定）vs 用户 config 123456789 = parseSave 硬检「save seed 7 does not match the world seed 123456789」——从菜单开 demo 即命名拒收（v1 门跑全用 seed 专用 config = 门未暴露）；11 场景普查 night 唯一非 config seed；**修 = demo scene seed 采纳**（applyDemoArgs 场景分支 pre-read 场景文件 seed【demoSceneSeed 纯 IO 面：gzip 魔数探测孪生 + 严格解码 + 根 numeric 'seed'，corrupt 命名】→ m_config.set("world.seed") = net WELCOME-seed / dmo fresh-seed 单源先例 → buildScene 以场景 seed 生世界）——确定性原则 = 「demo 的确定性永不骑用户 config」（mobs pin 注释孪生）：committed guide asset 自带地形；其余 10 个 config-seed 场景 = no-op 带（跨树 canary EXACT = 结构免疫实证）。**重猎否决记档**：config seed 123456789 下首批 roll = zombie/cow/skeleton/zombie（帧绝对：pick = splitmix64(seed ^ 0x9E…×frame) % totalWeight，P0/场景 time/day_length 全不可改【夜窗 light gate 恒定】）= 结构不可用，保留 seed 7 + 采纳面。③ **DSL 返回值形族（夜批四连捕获）**：`at()`/`click()`/`sweep_gradual()` 返回 **self**（游标占用事件族——赋值 = 帧变量变 Guide 对象 → 下游 `int()` TypeError / 静默游标错位），`look_point()`/`face_gradual()`/`walk_leg()` 返回 **landed 帧**（必须赋值）；纪律 = 写 beat 前核 docstring 的 Returns 行（PITS 485② at() 自返的第二案 + PITS 488① sweep 游标的形族扩展）。④ **火把 aim y53.5 = 1-cm 格边界抽奖**：站位 4-cm 漂移 + 插值 aim 1.3° 过冲 → 射线 y54 交点偏 1-cm 过格边 → 4 把全落 z+1 行（nn3 捕获：hhaim hit=26,53,-12 vs 意 -13，交点 -11.95 vs -12.01 边界两侧）；修 = 顶面中心 aim (cx+0.5, **54.0**, cz+0.5) = t≡1.0 交点恒 = aim 点、站位无关、四向 0.5-m margin（PITS 487⑥ river 火把的第二实证——**放置瞄点恒取目标格顶面中心，勿取格内低点**）。⑤ **夜窗 spawn = 帧绝对 roll 可预测 + kill 帧安全窗纪律**：类型 roll = f(seed, frame) 纯函数（Python 镜像 splitmix64 验证 4/4 逐字：f60 sheep/f90 chicken/f120 chicken/f150 zombie）；cap 检查在 roll 前 = cap tick 不消耗 roll；post-kill spawn = 首个有空 cap 的 tick 的 roll = f(kill 帧) → **kill 帧必须排布在 passive roll 窗**（night：kill f1775 → tick f1800 sheep = 预测与实测逐字；f1890/2130 skeleton 危险 tick 全避开；安全窗 f1741-1859）；长夜（v1 18000-f）= post-kill tick 更多 = 第二 hostile 的结构性风险（v1 f3540 cow = 侥幸形）。⑥ **hhmob probe 面 = /tmp 一次性工具重启清空族（PITS 317 边界 = repo）**：门 228 的 combat re-pin 依赖 arrow_sim.py/aim_from_log.py 在 /tmp（tmpfs 重启即失，门资产不可复建）→ in-tree 重建 = hhmob（每 15-f mob 名+位置，probe-gated 零 sim，hhpos 孪生——canary 无 --probe 全冷）+ 弹道求解器（水平 15-b/s 自眼 + drop 10t² + AABB 盒检 + 追击速度解交点）；附带 = v1 `g.sweep` legacy 形（单次瞬时 400-px mouse_move + 900-f 静观 = 5:03 死时 63% 的主源 + 平滑纪律违例）→ v2 sweep_gradual 240-f ×1。

- **index.json 重序列化格式漂移（PITS 464，门 246 ⑦-v2 装门装窗）**——`json.dump` 重写 index 时 ensure_ascii/indent 与 committed 格式不一致 = diff 全文件刷屏，且差点冲掉同文件里未提交的 build 章重组（house v2 落树时实证捕获）。纪律：index 编辑用**格式保真**（改完 `git diff` 必须只见目标行；或字符串级手术），改完 `--list-demos` 交叉检。
- **装玻璃期 debris 被磁吸进库存 = 终态实体口径须 magnet 化（PITS 463，门 246 ⑦-v2）**——house 装窗玻璃时 builder 站在窗上方 2 m（< 磁吸 2.5 m 范围）⇒ 5 块挖窗 debris **被吸进库存**（inv 13）而非 120 s 消散——终态断言按"消散"口径写必假红。纪律：终态实体/守恒式按**实际机制**写（磁吸化 vs 消散化 vs 点名留存），写前先 probe 实证 debris 去向。
- **门（封入口类块）必须 post-teardown 装（PITS 461，门 246 ⑦-v2）**——house v2 初稿把木门放在窗段后（slab 前）：实体门封住门洞 ⇒ builder 被困平台南侧，slab 拍 `NO candidate aim` 拒编。纪律：**任何"封入口/封走道"的放置拍，编译期须验证 builder 对其后所有工作区仍可达**（出口不变式对世界封闭的推广：不变式防"站进去出不来"，这条防"把路封死"）。
- **door 上扇只能自下经底扇 +Y 放（PITS 462，门 246 ⑦-v2）**——crown（ring header）遮挡门洞缺口列的上方视线，上扇 (4,55,−4) 自屋顶族全 belt 0.00；唯一活形 = 自平台瞄底扇 (4,54,−4) 的 +Y 顶面（依赖序：底先上后）。同类标本：任何"被上层结构盖住开口"的目标格，瞄准面集合要在放置前实测枚举，别按"应该有侧目"假设。
- **零级联证书按**相位**切，不按 cell 切（PITS 460，门 246 ⑦-v2）**——v2 插入窗玻璃拍后，证书边界若按"cell 是否变化"切，会切到 t2 墙的窗格（p20：窗格 = 挖+装双放置，cell 终态不变但拍变了）⇒ 证书错位。纪律：位级证书的切分单位 = **相位（世界集合不变的最大段）**，cell 级 diff 只作相位内部的检查。
- **跨轮两份状态不可互比；标定数值必须机器算（PITS 459，门 246 v3.52.0 demo 重拍批 ⑦ guide_house）**——每轮的 compile log/spec/save 是该轮树状态（代码+场景+config+缓存）的产物，引用上轮数字必带产物路径+编译口径；标本 = v66 报告的手算「3.9cm 穿缝余量」（两目标点分数混用）被 v67 的裁定采为前提，几何上根本不可能（真值 = 穿缝点在门缝东缘外 9.8cm）——编译期 loud 门 42s 抓住；纪律：交裁的数值一律出自脚本/编译打印，手算只做初筛。
- **场景静态资产是碰撞 actor 非装饰（PITS 458，门 246 重拍批 ⑦）**——scene 的 table (1,54,−1) 角部把 x2.2 列的南落 DOL 物理夹死（wall-sweep z=−1.0 命中 + landing seat_ok 双拒 = 正确拒收，别绕）；micro 标定的「干净列」（x3.5/4.5/5.5）与 scene 实际列不是一套坐标；纪律：任何 drop/landing 候选列先对 scene 静态物跑 sweep，再对 micro 标定列取交集。
- **路线 cost 帽 = 搜索预算非正确性门；改动须报冷缓存代价（PITS 457，门 246 重拍批 ⑦）**——MAX_COST_ROUTE 27.0 = 最长实证认证路线（S2top 27.0 恰过）；cap 入 reach_cache 键（6 元组），改动 = 全池冷重建（标本 v61：81 世界 × ~40s/世界）；纪律：任何 cache-key 失效改动开工前先报冷缓存代价（用户定案）；cap 调大只扩搜索、不放宽任何门。
- **场景库存按 dict 读 = 去重误读（PITS 456，门 246 重拍批 ⑦）**——spec/scene 的 inventory slots 列表按 {item:count} dict 读：planks 两槽 64+19 读成 19（后者覆前者），配方算术整体错；纪律：库存一律 `sum(count for slot)`，永不 dict 化（守恒断言 83 = 65+7+8+3 是它的执法面）。
- **step-up 分支悬崖：0.02m 起点偏移可翻转 step-up 帧量化 = 0.2m 到位错位（PITS 455，门 246 重拍批 ⑦）**——v68 标本：sleep 走位的级联把 b38 起点挪 0.02，爬上 S1 脚手架的 step-up clamp 事件翻帧，游戏实到 (1.70,55,−5.321) vs 模型 claim (1.50,55,−5.31)（0.204 > 0.12 belt），下游 40 拍全脱轨（35 屋顶格缺 + 8 地面 stray + 2 平台破格）；防御（现行）= 零级联位级证书（后缀 claim vs 游戏实证参照 spec ≤ 逐拍 belt，编译期 loud 拒收）；根治（walk-model 分支稳定性）未做 = KNOWN_ISSUES 已立。
- **sleep/open/capture 拍的 pose 判定恒真 = 审计盲点（PITS 454，门 246 重拍批 ⑦）**——pose（站位）与交互成败无关：v63 标本 = sleep no-op（射线中横梁）仍「ok 84」，终态的 respawn/time 才暴露；纪律：任何状态变更型 beat 的 judge 必须断效果（Slept 日志行 / respawn = 床中心 / time = 睡后公式 1e-4——hh_audit 三断言，缺一 = FAIL），pose 只是第一层。
- **交互几何 = reach + clearance + 邻近门三者独立，全查（PITS 453，门 246 重拍批 ⑦）**——bed gate b（feet→床格中心 ≤3.0，量脚不量射线，MC「within 3 blocks」）：v67 标本 = 射线全绿（hit=床 d2.97 + 穿缝 4.7cm + belt 0.03）游戏仍静默 no-op（脚 3.157 > 3.0，超 15.7cm）；纪律：每个 RMB 交互 beat 编译期过四门 = 眼原 DDA hit==目标（slab-aware box 穿越）+ 门缝 clearance ≥0.02 + gate b 脚距 + belt ≥0.03；游戏日志行是终审。
- **picker ∩ 可创作性：排序空间 ≠ 发射空间（PITS 452，门 246 重拍批 ⑦）**——final_close 选取器按图价排序但不校验赢家从 claim 姿的可创作性：v65/v68 标本 14.75 源 (2.7,57,−6.5) 的 +z press 踏上 y57 带格（climbs=True）只在发射时被 leg_plan 拒收；进一步（v68 内捕获）：谓词输入必须 = **claim 族**（节点 + 末腿轴 ±0.15m 残差 4 偏移最坏情形）而非裸节点——裸节点处 body 东缘 x3.0 与带格西面贴面（严格不等式过），任意东向残差即跨界；纪律 = 共享谓词 dol_press_ok（leg_plan raise / picker 跳过，一函数两用）。
- **final_close rest 网格的悬崖成员（n_post=0）不得唯一匹配（PITS 451，门 246 重拍批 ⑦）**——图边在 node 处用 rest₀ 匹配 seat（带内 0.04），leg_plan 从 claim 姿（transit 残差 0.2）重解 → 最小 rest 北移 0.11 = seat 物理不可达（v62 标本 (2.8,54,−0.7) loud refuse）；纪律 = 选取器要求内点 n_post ≥ 1（v63 修），且内点候选仍须过 452 的可创作性门。
- **出口不变式要区域判定，不要度数（PITS 450，门 246 重拍批 ⑦）**——「out-degree ≥1 即非陷阱」被 6 节点互撑口袋证伪（每节点度 1，整口袋封闭，站位困死）；纪律 = region_has_hub：从站位走图全出邻接到首个 hub（真区域 ∩ hub），tree-subtree 近似 = 假 PASS 源（v46 straddle 口袋同族）。
- **测量仪器本身有系统偏差（PITS 449，门 246 重拍批 ⑦）**——抛物线 solver（混合斜率 + 漏落地帧的 z-move）量出 −1.0900 vs 真值 −0.9836（0.1m 级）；纪律：落地类标定用游戏自身 hhpos 帧序列（帧精确）终裁，solver 只作初筛；标定表每个常数注测量仪器与其模型。
- **帧相位错配：游戏全帧离散 vs 模型连续混合体（PITS 448，门 246 重拍批 ⑦）**——open-fall 必须逐帧镜像游戏 tick 序（v58 (A) 整数帧 ledger）：跨界帧整帧移动 / k*=26 Euler 步 / 重力先于 y-move / 每帧 air-steer 2.0 进 claim / air = k*−1；max|signed_land| = 0.0000 帧精确（n=4）；纪律：任何 fall 类模型按游戏 tick 序构建，连续积分混入 = 1 帧错（落地帧的 z-move 是最常漏的一段）。
- **stepUp 需按住 wish（hold_to_press）；push-in = 恰 1 tick（PITS 447，门 246 重拍批 ⑦）**——单帧 tap 不 step（游戏 stepUp 在该 tick 重放整个 tick 位移，wish 须在场）；push-in 标定值 = 恰 1 tick 0.0717m（K_TICK_TRAVEL，hh_legcal 13 腿 11 个 ≤0.001m 实证）；纪律：所有 climb 类腿按 hold_to_press 发射（press 窗覆盖 step 帧）。
- **coast 必须积分到真停（kGroundDecelRate=12 衰减段 ~42f）（PITS 446，门 246 重拍批 ⑦）**——9f 截断标本 = −0.040/+0.075 两符号残差同一机制（coast 尾段漏积，符号随接近方向）；纪律 = walk_model 积分到 v<0.01 全滑止（hold + complete slide to rest），残差表 RESID 每档 n 次实测重钉。
- **候选池截断 = 静默过滤器（R6 三现形）（PITS 445，门 246 重拍批 ⑦）**——射线长 top-1200 / cost 帽 1200 / tier 配额：任何截断都在选择期判据之前跑，可把唯一可行站位静默滤掉（beat-81 标本：全池 belt 0.000 = 池里没有它，不是站位错）；纪律：池 cap 改动先枚举「截掉了多少候选、其中多少本可过门」，或证明 cap 是 cost 纯 top-k（有 cost 余量带）。
- **搜索空间 = 解空间（R7）：候选在可达集上生成（PITS 444，门 246 重拍批 ⑦）**——全格点生成把池灌满不可达站位（cost ∞）再触发 445 的截断；纪律 = 只在 reach() 可达集（与定价同源的 prev 图）上生成候选。
- **负坐标列中心 = c+0.5（PITS 409 族第三次现形）（PITS 443，门 246 重拍批 ⑦）**——本次伤及 DOL perch 判活（−X 侧词表偏 1 格，判活读了邻格静默放过）；纪律：一切整数格词表负侧 -N+0.5（非 -N-0.5），单测必含负列样本（409 首现 = 10d2 面晶词表，408/409 两族先例）。
- **悬挑块（脚格空 ∧ 头格实）= 墙，不是台阶（PITS 442，门 246 重拍批 ⑦）**——初版走位模型允许穿越（只查脚行）；游戏 stepUp 需脚行 = 台阶基底 + 其上两格全空，否则纯墙（entity.cpp:564 实测，v11 lift 两挑悬挑标本）；纪律 = hh_geom press 的 overhang case：c2（头）实 ∧ c（脚）空 → clamp，no climb、no walk-through。

- **回血门槛是饥饿 ≥6 不是「吃饱」+ 落地 drift 随走位模型版本漂（PITS 441，门 245 v3.52.0 demo 重拍批 ⑥ guide_regen）**——① 16b 原版顺序（摔 → 长观看 → 吃面包 → 等回血）里，`regen_hunger_threshold = 6`（config）+ 10s 门 → 两跳回血在吃面包**之前**就完成（探针 f3600 满血 vs f4212 进食）= 面包纯道具、叙事断裂——demo 教学 beat 的机制前置假设（「吃饱才回血」）必须探针实证，不能按 MC 印象写；本支重排 = 摔 → 落地即吃 → 看回血（tick1 落进食道内/后）。② 坠落类 beat 的 landing pin 随走位模型版本漂：16b 的 -10.04 是 pre-v3.36 标量模型 author 的 hold 时长，v3.36 矢量模型 hold 差 → 实落 -10.087（0.05m）——honest re-anchor 必须**本树探针重读**，跨版 pin 不搬运（PITS 436 续篇）。③ 静止观看段的长度 = 最后一个可见事件（tick2）+ ~5s 确认，不是「覆盖」思维的大 margin（初稿 1400f = tick2 后 20s 发呆，用户第四轮点名）。

- **guide_food 重拍十坑：demo 相机/走位/合成/工具链（PITS 440，门 244 v3.52.0 demo 重拍批 ⑤）**——① **齐平 dirt 条的挖射线被邻石顶面遮挡**（抬升 1 格 = 凸起条解；齐平版门内实证全链静默失败）。② **反向走跳残速过冲 0.45m/跳**（walk 模型对转向首跳失效——转向后 30f settle 再动）。③ **同排相邻 cross 块遮挡播种射线**（西站位 2m 射线先中已种邻株 = x3/x5 静默不种——南站位朝北 1m 平行射线零遮挡）。④ **E 面板 out 每点击只合 1 份**（UX-7 一点击一配方；1:1 配方 N 份 = N 轮 out/h2 点击，网格残留关面板不退回——初稿单轮 = h2 只 1 份 + g0 困 4 份）。⑤ **磁吸 2.5m 是范围非拾取距离**（远端拉取 200-700f 蠕动，掉粒 outlive 后续 beat——per-dig 驻留 150-240f 收粒 + 开面板前必须全齐）。⑥ **`$((n+500))` bash 陷阱 ×2**（n 是 python 打印值非 shell 变量 = 跑成 500 帧假终态——帧数先算好再面量入命令行）。⑦ **walk_leg 单帧 auto-face snap**（走位前一帧硬转到走路方向最多 180°——观众见「视野突然从面向方块变侧边沿着方块」+ 后续 beat 再转回的甩头；修 = face= 参数：平滑预转后面朝目标走路路，键 w/s/a/d 按走路方向相对面朝自动选）。⑧ **渐进瞄准改放置时序后 beat 帧计数落后 DSL cursor**（place 类 click 移到 landed+25、cursor 推进 > 脚本 `f += 25` 假设 → 后续 beat 逐格压缩堆叠、末格静默没放成 h2 余 1——place 类 beat 后一律 `f = g._now() + N` 重同步）。⑨ **serialize 漏写 growth_speed**（parse 收但 write 不收 = dmo 丢字段，前期全部「pace 6」参照跑实为 pace 1——M pin 整体作废按真 pace 重钉；dmo 是字段的唯一载体，round-trip 测试必双向）。⑩ **C++ raw string 定界符与 JSON 撞车**（`R"(...)"` 内容含 `)"` = 字面量提前终止 + 尾字节变内容——JSON 字面量用 `R"json(...)json"` 自定义定界符，且逐字节 od 核内容）。
- **门臂输入双坑：xdotool ESC tap 伪重复 + click --window 合成事件（PITS 438，门 243 v3.52.0 后续批 暂停面板）**——① 无头 X 环境下 xdotool `key Escape` tap 除物理按下外还产生 **~0.6s 后的伪重复 KEYDOWN**（X11 auto-repeat 形：keyup 在 SDL grab 态被吞 = 键「按住」，重复延迟 ~660ms 再按）→ 每个 ESC tap 可能 toggle 两次（释镜→暂停，或暂停→恢复）：门臂协议**不得假设 tap 数→状态映射**，须每 tap 后 drain 1.6s + 读日志尾态（Game paused / Game resumed 的最后一个）+ 不对齐再 tap 重对齐（6 次上限）。② xdotool `click --window` 走**合成事件**（XSendEvent send_event=True）= **SDL 不收**：点击静默落在帷空白处（getmouselocation 可实证指针位正确，按钮事件却到不了 SDL）——改 `mousedown 1` / `mouseup 1` **无 --window**（XTestFakeButtonEvent = 硬件形，落指针所在窗）。
- **项目 FNV 有两套 basis：字体 pin 是 17 位历史变体（PITS 439，门 243 v3.52.0 后续批 字体 +2）**——tests/test_font.cpp 的 fnv1a64Hex 与 entity/pathfind.cpp 用 basis 1469598103934665603（标准 FNV-1a 64 = 14695981039346656037，**少一位**）；net 的 assetFNV（net_proto.hpp）用的是标准 basis = 两套并存。一切历史 font.png / 区域 FNV pin 皆由 17 位变体函数产出——用标准算法重算 = **假 FAIL**（实证：同一 font.png 标准值 a29b076df0526872 vs 项目函数值 f5c00ef99dad4594，两值并存 = 重钉 FNV 的陷阱：永远取测试的 "Which is" 输出，永不手算）。不修函数本身（修 = 全部历史 pin 作废）。
- **demo 场景 fire real-dt = 字节再生不可能（PITS 437，门 242 v3.52.0
  4.0 demo 检查）**——mk_scene 的 fresh-90f 基础跑保留 worldgen 地下火
  簇，其 remaining/蔓延 = 墙钟（real-dt）依赖：同 spec 两次再生 fire 字
  节不同（4 簇→3 簇 + remaining 漂）= 含 fire 的场景资产无法字节钉（PITS
  385 无火域纪律的场景面）。对含火场景做编辑 = **字节手术**（committed
  .json.gz 载入 → 改 journal → gzip_pin 重编码，fire 状态按 committed
  冻结——demo 回放期内 fire 走 demo-dt 确定性不受影响）；新建场景选
  无火 seed 或 clear_fires（未做，YAGNI）。
- **行走模型漂移 → 旧 demo 脚本 waypoint 断轴对齐（PITS 436，门 242
  v3.52.0 4.0 demo 检查）**——v3.36 的 demo_author 向量行走模型升级
  （角进入速度轴归属 + 落点 ±0.03–0.09m 校准偏移）后，旧脚本（v3.32
  era）的轴对齐断言（|dx|<0.05 ∨ |dz|<0.05）失效：上腿落点的残余偏
  移让下腿成对角（mining 重拍 4 个 waypoint 重拟合：角点拆分 + 用
  实际落点 z 做 waypoint）。教训 = **重放旧 demo 构建脚本前先跑 debug
  落点打印**（walk_leg 前后 track 值），waypoint 按落点而非意图定；
  微腿（<0.2m 的对齐走位）直接删（kReach 4.09 容差内原地做）。
- **热循环（2×/vsync-off）墙钟双击窗误触（PITS 435，门 242 v3.52.0
  4.0 demo 检查）**——面板双击收集窗（CRAFT-7 0.3s）与 Space 双击飞
  窗 solo 读 nowSeconds()；demo 2× + vsync off = 热循环（每 sim 帧
  ~4ms 墙钟），dmo 的 50f 同槽左键对（0.83s authored）压缩到 0.2s <
  0.3s = 收集误触：carry-place-merge 模式在**单格**配方结果等价（木
  板幸存），在**多格环**配方（熔炉 8 环）= 收集吞掉全部已放格 → 产
  出 0 → 下游级联（C1 复现 = 2× novsync 无交互 9 面板错，P10 静默腐
  化 + P11 起报错）。修 = REPLAY 两窗读 m_simTime（demo-dt 累积 = 速
  度无关 + 确定；record/solo-live/net 原样 R2 位级）。教训 = **演示
  的输入节奏纪律（点击间隔）对回放速度是隐藏依赖**——凡是「 authored
  间隔 vs 墙钟阈值」的 sim 相邻逻辑，REPLAY 必须走 sim 时基。
- **观众 C 碰撞 + aimForward 前视翻转 = demo 交互被观众操作破坏
  （PITS 434，门 242 v3.52.0 4.0 demo 检查）**——demo 观众 C 与录制的
  C 事件**共同**循环 m_cameraMode；aimForward() 的 REPLAY 分支对
  ThirdFront 施加 V2-1 前视翻转 = **观众 C#2（正面视角）把 demo 玩家
  注入交互的射线翻转 180°** → 下一个容器 RMB 落空 →「panel is not
  open」级联（用户实机 f4528 三条；T2 复现首错同帧 41 条）。孪生面：
  观众轨道 base+offset 相对式在「玩家持续转身」的重拍 demo 里 = 用户
  整个相机被带着转（「旋转很奇怪」）→ 真轨道（绝对角 + 首次输入连续
  初始化）。教训 = **观众观察面与录制内容面的状态分界**：m_cameraMode
  被两个 C 源共写 = 碰撞根（修 = 观众 C 移除，模式只由录制序列重建）；
  观察面的任何状态若被 aimForward/交互消费 = 观众可破内容，审计必查
  （双 Input 隔离只管输入通道，不管共享状态）。另：2× 在 vsync on 下
  不提速（vsync 60fps 封顶 = 1× 墙钟），真提速 = vsync off 热循环——
  热循环本身 = PITS 435 的触发面。
- **全景边界混合带 + 旋转调参两连坑（PITS 433，门 241 v3.51.0
  V3-23）**——① **拼接边界的亚像素相位缝**：同一边界射线在两个
  tile 的像素网格上落点差半列——软内容无感，**硬边缘（云边/岩
  边/树影）在边界处读成 1px 台阶 = 用户所见「接缝」**（overlap
  捕获消视锥边后仍在——根因不是裁剪面 AA，是采样相位）；修 =
  边界 24 列混合带（strip 原列 × 邻 tile 同射线渲染线性混合，
  α 端点 0/1 = C0——同相机同射线仅差相位，混合 = 真抗锯齿，硬
  边台阶成斜坡；结构通用零调参，任何场景/种子/边界方位成立）。
  ② **旋转调参（yaw minimax）两连否决**：(a) 成本函数符号反了
  （旋转 +θ 后边界 i 显示旧列 i·600+θpx，初稿用 −θpx = 64 百分
  位复现）；(b) **前景视差破坏循环平移假设**——用旧 strip 剖面
  预测的 28.2° 最优，实渲反升 88 百分位（近景树在 yaw 旋转下
  的横向位移 ≠ 远景的云，1D 剖面循环移位模型只对视差可忽略的
  内容成立）；教训 = 密林 + 块状云的全方位高对比场景里，「旋转
  避开边缘」无解（8 条边界总撞上某条硬边），**治相位不治方位**
  （混合带）才是结构解。另：接缝断言用**局部尖峰带**（边界列对
  ≤ 1.5× 邻域 ±15 列中位数），不用绝对对比度百分位（合法内容
  边缘可近边界 = 假 FAIL 源）。
- - **全景周期布景 + 菜单键盘五坑（PITS 432，门 240 v3.50.0
  V3-22）**——① **Mat4::perspective 首参 = 垂直 FOV**：v3.48 的
  「tile 精确」把 45° 喂给垂直参——640×360 tile 实际水平覆盖
  2·atan(tan22.5°·640/360) = 72.7°，8 向跨 581.8° = 每向重叠
  27.7°：**每个拼接处场景回跳 27.7°**（用户所见「草地树木都对不
  上、存在割裂」）；列差接缝带量 ≤28 且回跳落雾区/同质地形可混
  过 ≤40 绝对带 = 门盲点族（门 238/239 双漏）。纪律 = N 向闭环
  环带每向**水平** FOV 必 = 360/N，喂投影前换算垂直参（2·atan
  (tan(h/2)·H/W)）；接缝带断言必用**边界梯度 vs tile 内参考比**
  （≥3x = 拼接不连续），绝对值带只当辅助。② **静止相机不扩流
  送**（kStreamTriggerDistance = 1 须玩家贴缺失列，生成域中心永
  不 engage）：全景宽地平线 = **同步列烘焙**（meshLoadedColumns：
  MeshJob worker 本体逐字主线程化），5000 帧预热走级联 = 6 分钟
  零网格的门内捕获。③ **loadedColumns 镜像 ≠ 世界 chunk map**：
  scene 的 ensureColumn 列在世界但不在镜像（setBlock first-touch
  的 incomplete-column 腰带），draw pass 恰遍历镜像 → 49-of-9400
  捕获；同步烘焙须**世界权威枚举 + 镜像回填**双做。④ **ring 半径
  单位 = chunk 列**（雾 chebyshev 的端 = radius×16 块）：mk_scene
  初稿按块实现（48 块 = 3 chunk）= 全景 ±3 列小贴片全帧纯天空
  捕获——生成类坐标参数先核单位再核量级。⑤ **布景锚定 = 相机
  相对**：初稿 feet 相对 → 龙（feet+15）在 +30 相机**下** 15 块
  出帧、Steve/池动物在正下方 −90° 出帧；池生成锚定 primary 玩
  家 = 可见中距动物须帧 0 布景（surfaceHeight+1 无坠伤 + 每
  index 黄金比例盐隔离流 + 无回调龙 = shoot/breath/growl 守卫
  no-op 的静默飞行）。
- - **全景读回滞后 + 覆盖门盲点（PITS 431，门 239 v3.49.0
  V3-21 续）**——① **双缓冲默认读缓冲 = GL_BACK：swap 后读 =
  上一帧**：项目零 glReadBuffer 调用，readFrontBuffer 的
  glReadPixels 读的是后缓冲——renderPanorama 旧序 render → swap
  → read 使 8 tile 逐帧滞后：tile 0 ← 预热帧（恰 = view 0
  相机）、tile 1 ← view 0、…、tile 7 ← view 6 = **view 7 的 45°
  从未入带 + view 0 重复**（用户复验报障「两端树木截断不闭合」的
  根——缺失窗内同一棵树劈两半）；缺陷签名 = **相邻 tile 像素恒等**
  （tile 1 == tile 0，mean abs 0.0），而 ×2 字节恒等（Mesa 行为
  确定）+ 相邻列差接缝带（滞后产物仍是合法场景环带）**双双抓
  不到**；纪律 = 要刚画完的帧 = **swap 前读**（后缓冲即本帧，呈现
  竞态出捕获面），swap 后读 = 上一帧（takeScreenshot 既有「落后一
  帧」语义 PITS 391② 独立不动）；环带类资产门臂必断言**角度覆
  盖**（相邻 tile 必异 mean abs < 0.01 判 FAIL + wrap 对为小场景
  梯度），列差带只是连续性不是覆盖性。② **门的视觉验证须到内容
  完整性**：门 237/238 的 ×2 恒等/≡ committed/边界目检全绿发布
  带 45° 缺口的环带——用户实机诊断直指「树木被截断」= 内容级缺
  口（非像素级跳变）；教训 = 环带/拼接类资产除像素连续外，须有一
  臂验证「N 向 × 每向角度 = 360° 全覆盖」（tile 恒等臂 = 最低成
  本形），新资产首臂必含。
- - **全景拼接 + 菜单 demo 返回三坑（PITS 430，门 238 v3.48.0
  V3-21）**——① **闭环环带的每向角度和 = 360°（tile 精确）**：
  初版用游戏 FOV 70° 拍 8 向（步长 45°）= 每帧重叠 25°、环带实
  跨 560°——pan 在 360° wrap = 200° 跳变（用户实机报障「右左衔接
  明显」）+ 相邻帧 25° 回卷重复带；纪律 = N 向闭环拼接的每向视场
  必须 = 360/N（render 的 FOV 覆写面 m_panoramaFovDegrees +
  effectiveRenderFov 双消费点【投影 + 天空像素换算】）；验证 =
  环带 tile 边界列 mean-abs-diff 带（亚像素边缘位移 <40，拼接错
  误 100+）。② **demo 的 pacing = 录制机的 dt（门臂定时纪律）**：
  本批机器 ~20fps 录制 → guide_nether 10865f 1× ≈ 9 min 实墙（初
  冒烟按 60fps 估 3 min = Q 在 demo 中途按下无效——面板未开）；
  门臂纪律 = **2× wheel（一次滚动 = nextSpeed 前进一档，与方向无
  关）+ finished 日志行轮询后 Q**（固定 sleep 必漂）。③ **re-exec
  返回的门面**：execv 保 pid（X 窗 id 常被复用——「新窗口 id ≠ 旧
  id」不可作重启判据，**日志 banner 计数 ×2 才是权威**）；teardown
  序 = 池 drain → 音频 → 窗口/SDL → execv（save/record 跳过——观察
  红线：返回 ≠ 写档）；/proc/self/exe 绝对路径（argv[0] 相对形的
  腰带）；**活捕 import ≠ 帧锁定截图**（全景 pan 相位随墙钟，两跑
  PNG 头区字节差 = 捕获方式工件非模拟差——状态确定性由帧锁定截图
  面执法【--menu-open 臂 ×2 RAW】，re-exec 返回门只取流程证据面
  【banner ×2 + 日志链路】，不作 EXACT 断言）。
- **主菜单 17d 门盲点 + 全景/等待实施五坑（PITS 429，门 237
  v3.47.0 V3-20）**——① **新菜单页须截图断言（门盲点族首案）**：
  「创建游？」缺字（戏 U+620F 不在 457 表）在 v3.46.0 发布后才被
  用户实机发现——门 236 的 S1 锚 = 标题页、canary = solo demo（绕菜
  单）、网络臂 = 日志断言，**无一覆盖多人页像素**；而 v3.46.0 文档
  误记「创建/游戏/加入全在 457 表」（侦察输出 戏 MISSING 被误读
  OK）——纪律 = 每个新菜单页进门至少一张 ×2 RAW 截图断言 + 词表核
  证输出须逐字回读（勿凭记忆转述）。② **全景/一次性渲染的两预热**：
  地形网格在 update() 的流送集成（buildScene 后 render-only = 纯
  天空——固定 dt 1/60 × 40 帧 update 预热解）+ Mesa 首次交换黑帧
  （首帧 render discard——tile-0 全黑捕获）；两预热缺一 = 背景缺
  地形/黑块。③ **全景 cover-fit 非 stretch**：5120×360 环带拉伸到
  竖窗 = 树木拉尖 + 云带噪化（截图捕获）——等比填充 UV（uSpan =
  (w/h)×(stripH/stripW) 裁宽满高）+ 闭环环带 GL_REPEAT 无缝平移；
  环带须 360° 闭合（view N-1 → view 0 连续）wrap 才无缝。④
  --list-demos 的 CJK 列宽 = %-20s 字节 padding（3 字节/字 = 列略
  偏）——终端 cosmetic 记录，非修。⑤ **net 臂的存档对跑须过火的
  real-dt 稳态帧**（PITS 385 族再确认）：等待臂 300f（≈5s 模拟）
  的宿主档 ×2 savenorm 差 = 1 簇火恰在燃尽边界（7 vs 8 fires +
  air/fire 块差）——火的 countdown = real dt，live lockstep 的
  两跑各 300 帧的实墙略异 → 边界翻面；700f（≈11.7s）火簇全燃尽
  稳态 = ×2 EXACT。纪律 = live net 臂的存档断言 ≥700f（demo 帧
  锁定臂豁免——dt 文件定 = 火亦确定）。
- - **主菜单 17d 多人/MOTD 门 236 前置四坑（PITS 428）**——①
  **WM 二窗互杀（OpenChamber 环境实证）**：第二个游戏进程的窗
  口映射时，**第一个**游戏窗口从 X 树消失（进程存活、SDL 正常
  渲染，xdotool search --pid 恒空）——双窗 xdotool 臂只有单向可
  行：受驱动窗必须是存活窗。定式 = 菜单主机臂【菜单先启 + CLI
  客后启（客窗死无害——CLI 无需输入）】/ 菜单客机臂【CLI 主机
  先启 + 菜单客后启（菜单窗存活可驱动）】，反序必败（4 连踩）；
  另窗口 id 随 WM reparent 变 BadWindow（windowactivate 后首次
  点击常成功、随后 stale）——findw 重试循环（search --pid +
  getwindowname 活性验证）是双窗臂必备。② **R7 的菜单面漏网**：
  「client never writes」原仅在 argv 层执法（--connect×--save
  拒收）——菜单加入运行时才设 m_args.connectHost，--save 可静默
  通过 = 客机退出写档可覆写主机槽（同 slot 名形）；修 = 写档
  单收口（run 尾 writeSave 门）加 `m_args.connectHost.empty()`
  守卫（CLI 客 argv 先拒 + 菜单客运行时名 = 双形单闸）。③ **60fps
  机的菜单臂帧预算**：机载漂移致菜单渲染 20→60fps，--frames 300
  的窗在操作序（~8-10s）中途退出 = BadWindow 假象（窗口死 =
  进程退出的首征）——菜单操作臂一律 --frames 700（17c 先例 300
  在 20fps 机够，帧预算是 fps 函数 PITS 416⑩ 续篇）。④ **xdotool
  名搜索环境污染**：用户 Firefox 标签「TokenMine.cpp | Open-
  Chamber」含产品名 = search --name "TokenMine" 假命中——锚定
  正则 ^TokenMine.cpp$ + 双进程臂用**异标题 config 变体**
  （window.title "TokenMine.cpp HOST"，HELLO 指纹不含 title 安
  全）+ search --pid（无 timeout 包装直跑 = _NET_WM_PID 可用，
  PITS 388① 正读）三路冗余。
- - **主菜单 17c 登陆/教学 + 门 235 前置四坑（PITS 427）**——①
  **背景构建未确认完成就改源 = 混合 .o 态 + 陈旧日志误判**（门 235
  前置实证）：版本 bump 全量重编还在后台跑时误信了**上一次运行写同
  路径**的 tests 日志（3017/3017 假完成信号）→ 中途 g139 插桩改
  源 → 后台 ninja（源变前启动）链接混入新 .o 的旧库 = `collect2: ld
  返回 1` + 前台 `cmake --build` 同 build 目录竞态 + 15-min timeout
  杀掉 zsh 后**孤儿 ninja 续跑**（pgrep -x ninja 探测存活）。纪律
  = 背景构建完成以**新二进制时间戳 + 本次运行专属日志文件**为证
  （不复用旧日志路径），插桩/改源前 `pgrep -x ninja` 必须为空；
  timeout 杀 zsh 不杀 ninja = 孤儿先例（等完 > 抢跑）。② **tier-2
  demo 行长文件名溢出**：初版「guide_materials.dmo · 07:03」@1.5
  穿出行 hover 条右缘（截图冒烟捕获）——修 = .dmo 剥除 + tier-2 行
  scale 1.0（tier-1 章行 1.5 不变）；最长 21 字符 @1.0 = 356 px 自
  x70 止 426 < 453 页宽（行 hit 宽 333 略窄于文本 = hover 条短于
  字，可接受记录）。③ **mm:ss 须 --list-demos 逐字公式**（total/
  3600, (total%3600)/60 非 ceil）：初稿 ceil(11387/60)=03:03 与
  --list-demos 03:09 不符——菜单显示 = main.cpp:601-605 单源镜像，
  纯函数 test 钉 index 真实值（03:09/04:13/03:01）。④ **文本输入
  追加默认名 + 清默认计数**（结构形：无光标，SDL 文本面
  append-only + backspace 尾部删）：默认 "player" 上直接 type =
  "playergate"——门臂先 N×BackSpace 清默认再 type；N 必须 = 默
  认名长度 6（初臂发 4 = 剩 "pl" + "gate" = "plgate" 假异常——
  两次实跑 0ms/150ms 间隔 4 键全消费 = frameBackspace 无同帧吞
  并，纯计数错）；日志行 `singleplayer's name 'gate'` = frameText
  + frameBackspace 双通路权威（名字会话态不入档，存档断言证不
  到此面）。
- - **主菜单 17b 设置页两坑（PITS 426，门 234 v3.44.0）**——① **表单
  value 列中心 = 标签右缘与按钮左缘的中点**：初版 (w-150)/2 = 151
  （453 UI 空间）→ 4 字符值文本（@1.5 ≈ 100 px）左缘 101 与标签右缘
  140 重叠（截图冒烟「视图距离80」叠字）——修 = w/2 + test 钉（表单
  三列布局【标签/值/按钮】的列界须先算再放文本）。② **菜单标题含版本
  串 = S1 锚逐版重锚**：标题版本行随 TM_VERSION 变 = 有意的像素变化
  ——S1 断言形 = ×2 逐字节【无输入可复现不变式】+ 与旧锚 diff 有界
  断言【95 px 单行 = 版本行】+ 重锚（base20 逐版跟进）；17c/17d 同
  款（菜单期的 S1 ≠ 游戏期 base19 的「结构免疫免重锚」——标题是像素
  活面）。
- - **主菜单 17a 实施三坑（PITS 425，门 233 v3.43.0 V3-17a）**——①
  **beginFrame viewport = DRAWABLE（render() 的双坐标系）**：renderMenu
  初版用 UI 空间（uiSize = 逻辑/ui.scale 的 453×496）调 beginFrame（=
  glViewport）→ 菜单内容压缩到左上角 453×496 区；纪律 = beginFrame
  (m_window.width(), m_window.height())【drawable】+ uiProjection
  (uiSize)【布局空间】（render() 的双尺寸分工——代码评审捕获，截图
  冒烟前未入门）。② **菜单 hover = 鼠标位置依赖面（S1 锚须 mouse-
  warp 纪律）**：无输入 f60 锚画面 = 标题菜单，hover 条按物理鼠标位置
  画（鼠标停在按钮上 = ×2 RAW 锚破）——门纪律 = S1 两跑各在窗口出现
  后 xdotool mousemove --window 到 (10,10)【全按钮外 = no-hover】=
  base20 锚的 defined mouse face（游戏期 S1 无此面——十字线固定中心、
  面板全关；菜单是首个鼠标位置入像素的无输入锚）。③ **字体增字 =
  代码点序插入 + 后缀重格（尾部追加否决）**：glyphUv = 有序表
  lower_bound（font.cpp）——尾部追加破排序不变量（热路径改线性扫 /
  两段表杂交）；项目机制（v3.15.0 于 / v3.14b 九 glyph 重格先例）=
  代码点序插入 + 其后扩展字形 +1..+N 重格 + atlas 增长（本例 2112→
  2208，region V3-10d 起 528/528 满）——top-512 红线平凡保 + 屏上像
  素恒等（同 bitmap 新 cell）；侦察「尾部 cell 433..453」建议 = 字符
  数与 cell 号混淆（扩展区实际 128..527）。④ **atlas 长度变 =
  归一化 v-UV 重缩放 = 跨二进制文本边缘差**（门 233 实证）：
  glyphUv 的 v = y / kFontAtlasHeight——atlas 2112→2208 后全部
  字形的 v 值变（内容同位但归一化坐标移 ~2%）→ GPU 线性过滤的
  亚 texel 采样偏移 → 文本抗锯齿边缘 92-118 px（0.01%）跨树差
  （canary 4 全中：finished 面板/toast/clock/badge 边缘；世界/
  图标/心行 0 差）——门面 = 字体增长相的 canary 跨树 RAW 首版
  带文本边缘白名单（逐 px 邻域 text-like 审计 + diffmap 留证），
  次版起两树同字体恢复 EXACT。
- - **存档扩展名重命名坑（PITS 424，门 232 v3.42.0 V3-18 存档扩展名）**
  ——① **路径族 = 参数化探测单源**：scene 交叉检初版沿用
  `scenesDir / (slot + ".json")` 硬编码后缀 + demoScenePath 硬编码
  committed 目录 → 11 个 scene 资产重命名后**全索引假拒**（"the
  scene 'pilot_mine' is not in assets/demos/scenes"，--list-demos
  rc 1）+ 测试的 scratch 目录面恒假拒（IndexCheckCrossFace 两测试
  红）——修 = demoSceneReadPath(name, dir = 默认) 两级探测（.json.gz
  先 legacy .json 后）参数化，交叉检/加载/测试同走单源。② **双形槽
  消费语义**：copy = 探测读 + **新形写**（复制即 legacy 槽名迁移）；
  rename/delete = **消费全槽**（双形皆存在时删孪生）——否则残留旧形
  污染 list 去重/摘要/存在性判。③ **list 去重优先级 = .json.gz 赢**
  （双形槽 surface 一次，摘要走探测 = 现形）——std::set 去重（字符集
  无 '.' = 无歧义 stem）。④ **WM 平铺漂移 = S1 几何破锚**（门 232
  捕获）：base19 锚 = 679×744 WM 平铺态（110+ 门同几何），门机 WM
  平铺布局漂移后游戏窗不再被 tile = 截图 1280×720（IHDR 第 19 字节
  = 宽字段 DIFF，内容全同不可比）——修 = S1 门 config 直接请求锚
  几何 679×744（config_s1.json 换 679/744 版，不再赌 WM 心情）= 锚
  几何门内钉死，S1 ≡ base19 恢复 ×2 BYTE-EXACT（第 113 次）。
- **死亡屏两帧臂裁剪坑（PITS 423，门 231 v3.41.0 V3-19 死亡屏计时）**
  ——① **死亡屏行 y 名义位 ≠ 渲染 bbox**：存活行名义 = h/2+74
  （line 表 offset），实际文本 top ≈ h/2+108（标题「你死了！」scale
  2.0 的 32-px 行步把后续行整体下推）——按名义位 crop（y428-456）
  裁到的是上一行「行走」= 恒 0 假 EXACT（新旧树全同文，修复不可见）；
  纪律 = crop 带先截图目测定 bbox 再裁（PITS 384⑤ 门窗口 HUD bbox
  先例的死亡屏续篇）。② **两帧臂 = 日冻结配置**：死亡后世界照跑
  （太阳动）= 0.55 黑罩后的天空背景帧间微差污染 crop 严格比对——
  day_length 1e7 冻日（300-f 差 = 太阳 <0.001° = 背景 0-diff）使
  存活行 crop 可 AE=0 严格 EXACT；对照臂（旧树活读）= AE 43/42 px
  （秒位字形差「4 秒→7 秒→10 秒」= 修复前爬升实证，既有 ×2 RAW 同
  帧协议抓不到跨帧漂移）。
- **末影龙 guide authoring 珍珠/嵌眼/出口门八坑（PITS 422，门 230
  v3.40.0 V3-16h② ② 末影龙）**——① **传送后视图 re-anchor = yaw +
  位置（pitch 已同步勿覆写）**：travelEnd 强制 yaw +π/2（朝西）+ 保
  pitch（= 12 嵌眼 aim −20.96°），pearl 保视图——author re-anchor 只
  x/y/z：(a) yaw stale = look_point 鼠标 delta 错 → 珍珠飞东南（gd5
  玩家死）；(b) pitch 覆写 −0.1 = 珍珠按 −18° 飞 4-m（gd6）。② **珍
  珠射程 = 仰角主导**：flat 12-m（gd7），28° 弧 = 40-m 全程一掷
  （v²sin2θ/g + 高度加成，eye y54.62 apex y59.5）——28° 西掷一穿
  entry platform 40-m 到出口门。③ **珍珠穿晶 = shatter_on_arrow 全
  projectile 扫掠吞珍珠**（gd10）：V3-10d 的箭碎晶扫掠对所有
  projectile 生效（含 pearl）——弧穿 (2,54,0) 晶盒 = 碎晶 + 珍珠消
  耗（无 teleport）；aim z−0.6 绕行。④ **egg box = LMB ray t0 陷阱**
  （gd14）：dragon_egg 非实心（aim 射线穿过）但 ray ORIGIN 在 egg
  box 内（眼位 (−0.34,54.62,0.41) ∈ egg (0,54,0)）= raycast 首命中
  t≈0 = LMB 挖蛋（hardness 0 瞬破 + 3600-f 会话重生）；center 站位
  眼位离 egg box ≥1-m（(1.0,1.0) pin，−x 晶射线擦 egg x-slab 时
  z0.93 > egg z-max 0.5 过）。⑤ **chunk 载竞 = 珍珠穿未载地形 / orb
  沉基岩洋**（gd17）：raw getBlock 未载 chunk = air（PITS 408⑤）——
  珍珠比地形流送早 40-f 过 origin chunk = 无碰撞 244-f 虚空飞到 kill
  plane；XP orb 在 pearl catchUpDisk 前穿未载 chunk 沉基岩洋 y5 持久
  end_xp_entities（12/23 沉 + 11 收集 = xp 92，streaming 时序产物）——
  throw timing 相对流送钉（f1593 throw 成立 / f1553 不成立，20-f
  偏移生死）。⑥ **step 事件行走漂移 0.5-m**（gd15）：walk_leg 穿
  frame step-up/down（出口门环 = 1-block 实心墙）模型未计 step 时耗
  → 0.49-m 漂移（author (0.5,2.5) vs actual (0.006,2.505)）→ 破晶
  aim 全 miss；honest-landing re-anchor pin（PITS 416/417 纪律）。
  ⑦ **rim 大 yaw 多 look 模型漂 = 破晶全 miss**（gd16/gd18）：rim
  (0.5,2.5) 连两大 yaw 旋转（141°+）的 author 模型漂 → 2 晶皆完好
  无 shattered 行（journal 无晶编辑 = 假「crystals 0」——晶 = worldgen
  非 journal，断言须查 shattered 行）；center (1.0,1.0) 小旋站位
  （1.62/3.56-m reach）= f1960/f2019 双碎实证（gd19）。⑧ **出口门环
  = 1-block 实心墙**：3×3 center（end_portal 非实心 y53）被 12 实心
  frame（顶 y54）环围——入 center = step-up + step-down；egg 悬
  center 上空（y54 非实心）；水晶坐 frame 顶 y54（中心 y55）。
- **末地 portal 嵌眼激活坑（PITS 421，门 230 v3.40.0 V3-16h② ② 末影龙）**——① **末帧嵌眼须在 GOOD cell**：ring 激活扫描只查
  嵌眼格的 **8 候选中心**（offset (±2,0)(0,±2)(±1,±2)，end_portal.cpp
  25-38），5×5 ring 中心 (cx,cz) 仅对 12 边框格中的 **8 格**是候选
  （顶/底行中格 + 左/右列中格 + 顶/底行非角格；侧列非中格 (x=4,z=5/7)
  (x=8,z=5/7) 的 offset 是 (±2,±1) 非候选）。12/12 嵌满但末帧在 BAD
  cell = **ring 全 eyed 却不激活**（实测 12 eyed + 0 end_portal）。
  解 = 末帧嵌 GOOD cell（如 (cx,cz-2) 顶行中格，offset (0,2)）。② **嵌
  眼 = 场景预置 frame**：end_portal_frame survival 不可得（destroyable
  false 无 recipe），demo 须场景预置 12 边框格 + 玩家持 12 ender_eye。
  ③ **4 角 = 缺口**：5×5 ring 的 4 角无 frame（air）= 玩家入 center 的
  通道（嵌眼时站 center 朝下 aim 12 边框格顶面 y55，比绕 ring 稳）。
- **下界门 guide authoring 传送坑（PITS 420，门 229 v3.39.0 V3-16h①
  ① 下界门）**——① **点火瞄准 = 底行顶面（朝内面）**：portal 框单格厚
  （内 air 与 obsidian 环共面），aim 环格**朝框内的面**（底行 y54 的 +y
  顶面：aim 点 (5.5,55,-3.5) 命中 (5,54,-4) 顶面，法向邻格 (5,55,-4) =
  interior → 点火）；aim 外侧面（法向邻格 = 框外）= 机制正确无反应
  （PITS 386① 同款，flint_and_steel 的 ignites_flamable 分支）。② **传送
  = 瞬移，author track 失效**：travel 换维度（8:1 映射），Guide 的
  self.x/y/z 不随瞬移更新 → **手动 re-anchor**（直设 g.x/g.y/g.z 到落点
  (1,55,-0.5)，无公开 set_pos API）——漏 re-anchor = 后续 walk_leg 从错
  位起算全脱轨。③ **返程 auto-re-travel 乒乓**：落点即在生成 portal 内
  （底中心 (1,55,-0.5) 重叠 portal 格 y55-57）→ 900-f 共享冷却后 auto
  返程 → 回 overworld 落点也在原 portal 内 → 再 auto 去下界（实测三振
  乒乓）。**规避 = 下 frame 到地面**（walk +z 4-m 离 frame，2-m 落 y53
  无坠伤）→ 出 portal AABB = 无 re-travel；本支终态在下界地面（非 portal
  内）。④ **下界 frame 悬空 2-m**：生成 portal 帧 y54-58（底行 obsidian
  y54 顶 y55），下界高原面 y53 → frame 悬 2-m，落点 y55 站 obsidian 底
  行（非浮空）；下 frame = 2-m 落（fall offset 3 无坠伤）。
- **黑夜 guide authoring 弓箭 combat 八坑（PITS 419，门 228 v3.38.0
  V3-16g ⑩ 黑夜历险）**——① **弓 = 短程武器（flat range v²/g =
  11.25m）**：shoot_speed 15 + g 20 → 平射极限 11.25m；14-19m 处任何
  ≤12m 上仰 lead 都不中（arrow_sim.py 实证 19m/14m 全 NO HIT）——
  v14「19m 站射 4 箭全 miss」= 纯弹道 drop（箭初速 vy=0，19m 落
  10·(19/15)² = 16m）。combat 必须 ≤10m，aim 带垂直 drop lead（7m
  = +1.8m / 5m = +0.9m / 3m = +0.4m / 2m = +0.15m，mid-window 取值
  留 ±1m 边际）。② **箭在 RELEASE 发射非 press**：bow draw 于 RMB
  press 累积、release（wasReleased）才发射——4 箭实际发射帧 =
  press+96f。aim→release 的 121f 里追击 zombie 朝玩家推进 1.6m →
  按 press 帧位置 aim 必欠；须按 **release 帧**位置 aim（zombie 朝
  玩家来 = 无水平 lead，只垂直 drop lead）。③ **hold=96 有 1-frame
  欠拉边界 = 99% power**：满拉 = 1.6s = 96f，但注册 1-frame 滞后给
  1.583s → power 0.99 → 4.95/箭 → 4 箭 19.79 < 20 → zombie 0.2hp
  存活续 melee（v19 实证）；**hold=100**（1.667s > cap）保满力。
  ④ **箭 knockback = 定点迭代**：箭中 = 4 b/s 水平 + 2.5 lift 击退
  （arrowKnockback，Phase 42），zombie 轨迹依赖哪几箭命中 → aim 须
  按**实测**位置迭代 pin（v15→v19：2→2→3→3→4 命中，5 轮收敛）；
  「无 knockback = 路径与 aim 独立」只对 wander/瞬移 mob 成立，追击
  mob 被击退。⑤ **持 launcher 时 RMB = 拉弓非开容器**：combat 后弓
  仍在手，s5 的 open_ahead（RMB）被 bow draw 吞 → table 不开 = 35
  panel error；开容器前须 g.select 切**非弓非块**物（sticks，digit
  6）。⑥ **火把放置 = 先走到点再放**：place-after-walk = 6-7m aim >
  kReach 4.09 拒收（v22 1-of-4）；每把先 walk_to 目标格南 2m，再
  face + look_point + click。⑦ **zombie 自 spawn 即追**：seed 7 的
  zombie f150 距玩家 4.6m < detect 16 → 立即追，s2 kite 期玩家受 6
  伤（20→14）自然回血 s4 满；无 skeleton seed = seedhunt 8 粒实证
  （skeleton 箭带 10s wither = 站桩 9s 死，spider 1.0 b/s 打不过
  11.5m 列 kite 账本）。⑧ **inv_grid = 3×3 制作网格非背包**（E 2×2
  = 格 0/1/3/4 三列式 r*3+c）：备料放背包 slot 13/14（b4/b5 词表）
  非 inv_grid（v11 捕获：grid cell 4 撞 E 面板 g3 = table pattern
  破）；panel tap 间隔 ≥25f（20f 双击收集窗边界吞点击，16a pilot
  形）；bow pattern " S "/"S P "/" S " 的 P = **g5**（MR idx 5）非
  g4；select(n) = digit n = h(n-1)（table h4=5 / bow h6=7 / torch
  h8=9）；carry 换货语义 = 取 B 前先 merge 回（out 前 carry 须空）。
- **河流 guide authoring 十六坑（PITS 418，门 227 v3.37.0 V3-16f ⑨
  河流）**——① **journal 重复块响亮拒**：mk_scene campfires 面只写
  state entry（块须 spec blocks 自携 "campfire"，自 append 同格 =
  load 侧 "duplicate block edits" 拒）。② **2-deep 池顶层源不水平
  传播**：流体模型 resting on same-kind fluid = B 规则（无 spread）
  → 舀痕永久空洞；1-deep 池（石底）舀痕 = 邻源 1 tick 补 level-7
  稳（不升 8——底下是块）【probe B 实证，定案 1-deep + 2 痕入终态
  钉】。③ **第二舀必换源格**：level-7 痕不可舀（isSource =
  level==8 严格），同 aim 二次 RMB 静默 no-op；aim 换池远角源
  (19)/(20,53,-13) DDA 逐射线核。④ **沟端列长穿线 = 挖后卡死**：
  列 x17.5 穿沟端格 (17,53,-7) 挖前实心可走/挖后 1 落洞 + step-up
  失败（W hold 撞墙停沟底）；干路 = bank 行 z-5.5/z-9.0 + x18.5
  列（沟东 bank）+ x17.5 限池缘段。⑤ **mk_scene fire remaining =
  real-dt**：base 90f 跑 worldgen 火随墙钟漂 → 场景资产 = 构建时刻
  快照（幂等 = 同次双跑字节恒等，重生成 = 有意动作）。⑥ **--demo-
  author 输出 <timeline>.dmo**（手动 mv committed 名）。⑦ **demo
  scene 只解析 assets/demos/scenes/**（probe 场景临时拷入后删不
  入库）。⑧ **timeline 键词表小写**（space/w/c/e/1..9 响亮拒）。
  ⑨ **zsh 函数 $GC 展开空**（调用无 $，否则 "command not found:
  norm" 静默吞 savenorm 对比）。⑩ **游泳腿 = 显式 hold + 相对
  坐标**：WALK 模型（4.3 + 指数 ramp）不适用 swim（3.1 恒定 +
  被动浮）——hold 15/252/space25/30 probe v3 pin + 腿全相对 track
  （sx = g.x − N）；walk 模型 hold 过冲 3.4-m 落自然地形假 PASS =
  pos 断言须带 y + 平台域。⑪ **walk_leg 显式 hold = 帧非米**：
  显式 hold 仅 probe-pinned 异 pace 腿（swim/fall 短 hold）；普通
  行走腿 = 模型解（hold=None）——step-in 30f 按 ramp 建模 = 2-m 走
  行跳落点 → 每 dig aim 偏一格（x9 回瞄 x8 石裸手 45f 静默空挥，
  track-实际 >1-m s4 belt 捕获）。⑫ **campfire 格内侧面挖邻格 =
  必中 campfire**（块射线首 non-air 格 cross 可打）：陡 pitch 的
  y54 穿越点 = 站 x+0.3 < 目标格带 → 首命中 campfire 顶面 45f
  hold 静默挖掉营火（dirt 14/15 捕获）；修 = 邻格顶面挖（step-up
  爬泥 + 垂直下打 + fall 回 + g.y=53 诚实 track）。⑬ **mid-coast
  1-m 横向 jog = 漂移放大器**（s7 三轮 + 游泳入口两实例）：2-m 腿
  释放滑行中换向 jog 几乎不执行 + 后位腿继承 0.2-0.5-m 偏移 +
  4-m 东腿 coast 的 at(20) settle 不足 = 入口 x +1.77-m 东冲（20.27
  实测 vs 18.5 track）→ 252-f 泳 pin 短停 x6.25 河心 y53 → 后续
  20-m 巡视东腿冲过平台缘 y38 hp13；**纪律 = 关键 aim/entry 站位
  只由 2-m 分块列/行末端到达且末腿与 aim 轴正交（入口列走 z 末
  腿 = coast 仅 z 向，x 列锁定）**。⑭ **倒水/顶面 aim 站位 = 先算
  y(eye−1.62) 穿越点落格**：陡 pitch 射线 y54 穿越 = 站前 0.6-m——
  穿越点所在行决定首 solid（bank 泥顶 vs 沟底石顶）：站位须在
  目标格行内（z-7 沟行 = 0.3-m z 穿越容差），z-5.5 站位（bank
  行）几何不可倒水。⑮ **池格非实心 = 干路选列须验整列身下实心**
  （x18.5 列穿池 z-10/-11 → 落水游泳 3.1 b/s step-in 15f 不足停
  池心 s6 链 FAIL；池西缘走 x17.5 列）。⑯ **demo finished = 模拟
  冻结（still-frame 语义）**：回放达末帧后世界停 tick（退出存档
  记冻结态——s8 段 F+100 存档东倒 6-tick cascade 仅 1 tick；
  dwell 120→240-f 后完整 V 形 arm A ×2 实证）；**纪律 = 最后世界
  作用动作后 dwell ≥240-f**。
- **材料 guide authoring 二十二坑（PITS 417，门 226 v3.36.0 V3-16e ⑧ 材料）**——① **ENT-7 步行惯性 = 恒定 m/s 不存在（十一版 6 种失败形的统一根因）**：ground 行走 = 指数逼近 walkSpeed 4.3（kGroundAccelRate 8.0）+ 松键指数滑动（kGroundDecelRate 12.0，kVelocityStopEps 0.001，player.cpp 358-394）——每腿门到门距离是 hold 长度的函数（33f hold = 2.2173 m 稳态，非 33×4.3/60=2.365 也非 33×3.55/60=1.953）。v3.1-v3.12 的 WALK 常数两代皆错：4.3 名义（v3.5：2m 腿 30f=2.012 近准但 1m 腿 16f=1.073 偏 +7%，叠加旧二进制锁 flap → 实测 14.18m 误归因"3.55 实测速度"）/ 3.55（v3.10 margin0：每腿过冲+11% 乱挖 8/34；v3.11 margin+16：过冲 +27% 飞出平台 0/34 死亡）。**定案（v3.13）= 作者侧 ENT-7 镜像模型**（demo_author.py _walk_dd/_walk_hold_for 稳态表 argmin ±0.04 断言 + Guide._walkV 速度跟踪：全部 cursor 推进处 _coast/_to 滑行记账——非 walk beat 的间隙也消耗残余速度，漏记 = 链式腿 entry 漂移）；模型对探针链 15.4917 vs 实测 15.4922 = 0.0005 m 吻合；混合腿探针（2/1/1.1/3/2 m = 12.1 m）x err +0.0175 m、z err 0.0000 = PASS。② **探针协议**：单长 leg 测的是平均速度（ramp 摊平）≠ 短腿真实行为——探针必须复刻 dmo 的 leg 形状（链式 2m = 33f 主体）+ 混合 leg 类终验；z 漂移读数 = 方向 bias 判据（walk_leg auto-face 精确，15 m 0.0000 m 实证）；**手写 walk_to/walk_leg 必须 `f = g.walk_leg(...)`**（丢返回值 = 全腿同帧折叠，probe1/probe2 曾整批数据作废）；存档 yaw = 连续弧度（mod 2π 判位，-56.5487 rad ≡ 0）。③ **锁 flap 门内捕获（= 真 bug，3 行 C++ 修保留为防御纵深）**：demo 玩家 sim 锁门 = 物理指针锁 relativeMouseMode()（game_frame 的 inputLocked 镜像 →Player::update 丢 mouse delta；game_interaction mine 门【未锁 LMB = 捕获非挖掘】；game_ui UI 组）——用户在机切走 → 失焦 → OS 释放 relative-mouse →未聚焦重抓失败 → 整窗注入的旋转/挖掘被丢弃（W 键不 gate = 行走继续但方向冻结相机 = B1 trench 形签名）。修 = demo 模式（m_demoPlayer 存在）三处强制 inputLocked = true（demo 玩家 = 纯注入，V3-9 设计兑现）；**f0 capture tap 语义变**（f0 down 走 mine 分支 = 1f 挖掘——f0 线 hardness-0 目标会瞬破：场景 f0 线须 air 或 dmo 重锚；probe 实证本场景 ents 0）；聚焦窗位级不变（canary 4 EXACT 执法）。④ **AABB pin 组合几何 = 死路（6 版 pin 方案全灭的教训）**：停块 + 树干 x-pin + 上层 tier 挡射线，在 0.5-1.5 m 步行抖动下逐版以不同形失败（停块不可达/z 带重叠边际/tier 行 DDA 翻转）——**漂移源不除，几何 pin 无解**；除源 = ① 的模型校准（每腿 ≤0.035 m）后 pin 全撤复原。⑤ **花 tap 的 1m 格 DDA 边界**：hardness 0 = 1f tap 瞬破，tap 的射线对 1m 面边界极敏感——leg 过冲（+0.01~0.21 m）把击点推过格边界 = 顺破射线后方（v3.10 的 B5 花 1/6 形）；模型校准后每腿 ±0.035 m 内 = 结构免疫。⑥ **g139_instrument.py 需 `<tree-dir>` 参数**（缺参 = IndexError）+ `python3 script 2>&1 | tail -2 && build && echo READY` 的管道吞退出码 =假 READY（PITS 387 族续）：插桩器验证 = 看 "instrumented ... 27 markers"行 + rc 独立断言，READY 标记后接 `&& echo` 之前必须无管道。⑦ **性能 A/B 旧树重建纪律**：perf 树 = 其自身 commit 的插桩器（PITS 387）——tm_v335（00cb62a）跑自己的 tools/g139_instrument.py 绝对路径参数；当前树 g139 源已插（27 标记，锁修复未触锚点 rc 0）但构建在 arm A 后（ETXTBSY），perf 完成后**须还原**（game_init.cpp = git checkout HEAD；game_frame.cpp = HEAD 版 + 重贴 3 行锁修复；删 g139win.hpp）再重建 + 2998。⑧ **STAND-ON 踩层 tap = 掉层 + step-up = 步行模型外的漂移源（v3.13 诊断实证）**：破掉脚下层（标本在 y53 层 = 平台表层）→ 玩家掉 1m（feet y54→y53）→后续 walk leg 跨越完整层时 stepUp 1m（攀爬帧水平位移 < 平帧）→ 每处 fall+stepUp 损耗 0.3-0.6m 且方向随路几何 = 探针（平直无碰撞链）不可见的校准外漂移。诊断实证（v3.13 dmo）：f7200（B2 前）real vs track (+0.02,+0.10) 贴轨；f11070（B1 wood(7) beat）real (8.323,-16.3) vs track (7.5,-15.5) = (+0.82,-0.80) 45° 1.16m；f12100 real (10.544,-15.7) vs track (9.4,-18.5) = (+1.14,+2.8)——B2 区两次 sand STAND-ON 掉层 + 两次 step-up 的累积。定案 = **一切标本 tap 站相邻完整层 side-above**（aim 标本顶面中心：射线过 y54 平面时入标本 cell 的 DDA 核证），场景几何不得让玩家站在将破的格上——drop/step-up 是 ENT-7 门到门模型（平直链标定）的适用域外，结构回避而非参数吸收。⑨ **aim 点必须逐 beat 核在面/顶面 cell 带内**（v3.13 实证：wood(4)/(10) 的 aim z-18.5 在 +X/-X 面 z 带 [-20,-19) 外 0.5m = 射线水平掠过面南侧打空；雪 (9,53,-5) 的 aim (9.5,54.0,-4.5) 从 (9.5,-5.5) 发射 = 过 y54 后入 (9,53,-5) cell 若已破则穿透打石 partial = 冗余且错）。DDA 手算核证纪律：aim 点 ∈ 目标 cell 的面带/顶面带 + 射线首个 solid cell = 目标（逐 beat，含 over-dig 尾的后续 cell）。⑩ **tour 走线 × 场景几何 AABB 碰撞 = 固定腿长偏移的批量源（probe7 插桩定案）**：走线穿过 y54/55 实体 cell（树干/仙人掌/矿丘）→ 玩家 AABB 接触停墙（wall-slide）→ 后续固定长度腿保持偏移（track 不知碰撞）→ 一切 beat 从偏移位 aim 打偏（arm A v3.14 的 B1 出口 z-18.0 撞 wood(4) trunk →卡 x4.3 → 8.2m 偏移 → B3 0/6 + 雪 patch (4,53,-6/-5) 破 = 签名）。插桩签名 = W=1 ∧ vx=0.0000 ∧ x 冻结 ∧ z 沿墙微漂（probe7 f96 实证）。**审计纪律**：tour 全走线 × 场景 y54/55 实体做 AABB 带（±0.3）重叠核（cell 范围 [c,c+1) 严格不等式）：花族 solid:false 排除 / 先破后走的标本排除（B6 萤石假阳）/ **破树干留上层 y55 完好 = 仍挡身体 y54-55.62**（出口线须走 trunk z 带外 ≥0.2m）/ 0.2m 边际在 ±0.035 校准抖动下可用。⑪ **探针的 Guide pos ≠ 世界 pos**：dmo 的 world spec = 场景存档（玩家起始 = 场景 player pos），Guide(pos=...) 只进作者 track 不进世界——探针 pos 须 = 场景 player pos，否则 track/世界错位探针作废（probe4）。探针走线也须过碰撞审计（probe6/7 撞矿丘作废）。⑫ **cell 范围读反 = aim "修"反**：cell (x,y,z) 覆盖 [x,x+1)×[y,y+1)×[z,z+1)——trunk (4,54,-19) 的 z 带 = [-19,-18)（非 [-20,-19)）：v3.14 把 wood(4/10) 的 aim 从 z-18.5（= 面带中心）"修"到 z-19.5（= 面带外 1m）= 误修（面 z 带读反 1 cell）。aim 点的 DDA 核证必须用 [c,c+1) 语义。⑬ **demo 确定性 = 物理锁读取全门控（③ 的 3 处之外，canary RAW diff 捕获的 7 处）**：canary 4 demo 新 vs 旧二进制 RAW 截图 byte 35/36 差异 + savenorm EXACT = 像素面分叉但 sim 位级恒等 → 渲染/会话态成因。example 全帧空间渐变 diff（909631 px，四象限 meanΔ 系统性偏移）= 视角不同非文字叠层→ **C 相机会话态**：game_ui C toggle 直读 `m_window.relativeMouseMode()`，Mesa 无头物理锁 flap（focus/grab 环境非确定）→ 同一 C 事件（example f255-260 / tutorial_build ×6，sdl_key 99 实证）一 run 处理一 run 丢弃→ cameraMode First↔ThirdBack 分叉（不存档 = savenorm 盲区）。审计全部 12 处 relativeMouseMode() 读取，7 处须 demo 门控（sim 面或截图确定面）：C 相机（会话态）/ T 教程（存档面）/ HUD locked（截图面）/ 进食通道（存档面）/ ESC 退出（环境暴露面）/ 手臂渲染 / 准星渲染（后两者 = tutorial_dig/fly 无 C 亦 RAW diff 的成因）；2 处有意不门控：脚步音（仅声音）/ net FrameState（与 demo 互斥）。修 = 全 10 处 `(m_demoPlayer ? true : ...)`。**纪律 = demo 玩家路径上的一切物理状态读取必须经 m_demoPlayer 门控——指针锁定 = 环境属性，不得进入 demo 的 sim/渲染面；新读点引入时按 12 处 grep 清单审计。**⑭ **掉落物 120s 消散 + 磁力纯水平 = 坑内掉落必失（guide authoring 的收集红线）**：item 寿命 kDespawnSeconds 120s（7200f，MC 同款）+ 拾取 =物品 bottom-center ↔ 玩家 bottom-center 3D ≤1.0（bob 0.05 纯渲染）+磁力位移 y 分量恒 0（"ledge-gap pull is the player's to walk down"）→1m 坑（y53 地板格破碎）内物品：垂直恰 1.0 + scatter → 恒 >1.0 =站坑正上方也拾不到 → 120s 消散 = 库存缺失 + entities 0 的签名（门内实证 19 件：dirt 2/sand 4/snow 8/cobble 4/spruce 1）。**定案 = 一切标本破格须使掉落物落玩家层面**（y54 凸块范式：花/羊毛/仙人掌/树干节拍实证收集）——地板格标本改凸块化而非"破后下坑拾取"（坑内拾取= 步行模型外的 fall/step-up 段 = 校准外漂移源 + 1m 坠伤边界）。⑮ **B4 链破 = 工具切换时序的隐藏变量**：g.select(f, 2) 只在第一列 stone 节拍后切一次 → 后续 stone 节拍全带镐（2.5s = 150f）：镐 stone 0.5625s + ore 1.125s + 后排 stone 0.5625s = 2.25s < 2.5s →单节拍链破 3 格（过挖 4 格的根因）；x16 列 = select 前裸手 stone 节拍 = 干净（同形 12 版未察觉 = 列间工具态差异）。**审计纪律**：逐节拍 tool 状态必须从 dmo 的 Digit 键事件推（SDL3 键码 Digit1=49/Digit2=50/.../Digit0=48——48 非 Digit1），hold/时长仿真须含 wrong-tool ×0.1 罚（SURV-8）：镐对 wood/grass/sand/snow/cactus = 0.2 速度（15s/0.9s/0.75→3.75s/0.15→0.75s/0.6→3.0s）。⑯ **aim 点落 4 格角点 = DDA 跳格**：aim (10.0,54.5,-18.0) 恰在 x+z 双平面交点（ray 同帧跨两轴 → DDA 双轴同步进 → 目标 cell (10,54,-19) 被整体跳过，首 solid = 后方地板）——aim 点必须至少一轴严格在目标 cell 带内（面中心/面内点：(10.0,54.5,-18.5) 的 z 严格内部 ✓）。look_point 的 atan2 无此保护（纯几何），审计的 DDA 仿真须复刻游戏的同帧双跨行为（tMax 相等时多轴同步进）。⑰ **作者行走模型稳态链假设 = rest-entry 腿系统性短走 ~0.19m**（gate-226 根因 7，12 轮根因迭代的最后一坑）：_walk_hold_for(d) 用 steady-chain 表（80 次迭代 warmup 的 entry ≈ 0.71 m/s = 前腿滑行残留）解 hold 帧数，但 break_at 的 90f+ 静置后 _walkV 已被 _coast 衰减到 0——rest-entry 腿用 chain 表的 16f 实走仅 0.918m（v=0 起步的 16f 指数逼近 + 9f 滑行），系统性短 ~0.19m；v3.19 的 B1 出口 1m 腿实测 +0.197m 偏移（track 假设 1.0m 精确到达）= 该坑的实机形（方向/符号随前后腿组合）。chain 行为本身是校准过的（7×33f 链 15.4922 vs 模型 15.4917）——**修 = hold 求解必须按实际 entry 速度**（_walk_dd(n, entry) 逐 n，entry = 跟踪的 _walkV）：rest-entry 1m=17f / 2m=31f，chain 16f/30f 不变。教训：镜像模型的状态变量（entry 速度）必须在每个调用点传真值，"稳态表"只对稳态调用合法；段验证的 pos ±0.5m 金丝雀是此类坑的最终兜底（S1 实证 0.05/0.07m = 修后精度）。⑱ **磁吸 = 速度模型 + ready 后当帧即拾（无停留要求）**（旧理解两处皆错）：pickupMagnetRadialSpeed = 6×(1-d/2.5)² 是**速度**（非加速度，d>2.5 恒 0）；前 0.5s（30f，MC 10-tick 同款）pickupReady 假 = 不吸不拾；ready 后 d≤1.0m = **当帧进库存**（路过一帧即可，无 dwell）；item 底中心 ↔ 玩家底中心 3D 距。推论：stand 距 drop 2.0m 的磁吸需~2.9-4.7s 站定才够（v3.19 wood(10) 3.3s 站定窗 + 0.5s ready = 丢失实证）；2.24m 恒不可行（19s）。**guide authoring 的收集红线 = 每个 drop 在 T0+30f 后必有轨迹帧 ≤1.05m**（stand d≤1.0 或 detour leg 到 d=1.0 点；3.0m 的"路过顺收"不可依赖——v3.19 的 wool(27) 3.16m 靠后路恰好 1.0m 点 = 侥幸形，v3.20 全部显式化）。⑲ **自家树干 y55 层拦体带通过线**（B3 z-4.5 线 2 处碰撞 = 审计捕获）：破 y54 底格后 y55+ 层仍实——玩家体带 y[54,55.8) 与 (55,56) 层 y 重叠 0.8m → 同柱任何 z 线在层格 z 带内 0.2m+ 通过 = 碰撞（非角接触级，是 0.6m 正重叠）。审计的 SOLID 集必须含 y55（碰撞带 y∈{54,55}，不只是 y54 凸块）；"破后通过"只免除被破格本身，层格须绕（z-3.5/z-5.5 类线或 0.8m+ 净距列）。⑳ **分段前缀验证的 trim 纪律**（gate-226 用户定案形，≤30 段）：前缀 dmo = timeline 过滤 at_frame≤F + F 处 wheel-0 事件延长按（长度= max(at_frame+1, hold.until_frame+1) 的 C++ author 口径）；**跨 F 的 hold（at_frame≤F<until_frame）= 边界非静默点 = 响亮拒**（F 取 break settle 尾 / walk settle 尾 / observe 尾等返回帧）；边界帧的"finished" 行 = 段完成权威。前缀回放 = 全跑逐帧恒等（确定性）→段 PASS 的结论可传递（前段不重验）。首 FAIL 即停 = 上游修复后仅重跑失败段及以后（省 2.5-3h 全链）。㉑ **角进入速度的轴归属 = 向量模型的最后一块**（gate-226 根因 8，v3.21）：行走速度是**向量**——拐角处进入速度沿旧轴（垂直于新腿）：新腿轴分量从 ~0 起步（scalar 模型假设 entry 沿轴 = 每腿沿轴短走 0.02-0.16m + 旧分量在 W 期间 (1-FA) 衰减 = 横向漂移 0.07-0.08m/角，25 腿累积 0.7m = B4 段脱轨：coal 未破 + 地板过挖 + 位置偏 0.71m）；rest-entry 腿的 per-frame 计算本身精确（17f +0.010 实测 vs +0.0096 模型）——偏差不在帧循环在 entry 归属。修 = 全向量化（轴逼近 T /垂直 (1-FA) 衰减 / coast 双分量 / 负轴符号翻转【axis>=1 条件把 z 腿当 x 腿 = "11m-at-8f" 响亮断言捕获】）+ 诚实落点（不再强制航点）+ at()/settle 间隙滑行带位移（S1 +0.052m 实证）。**可表达带**：同向 coast-entry ~0.7 m/s 时 8f 最小腿 = 0.66m——sub-0.66m 残差不可 walk（0.16m 微腿 = 响亮断言），walk_to = 主导轴 2m 分块 + <2m 精确残差 + 横向 ≤0.15m snap（下一主轴自校正）。教训：镜像模型的**状态必须是游戏状态的同构**（向量 vs 标量 = 角几何的隐假设），"校准到探针"只覆盖探针的形状（同轴链），换形状（角/残差/间隙）就露馅。㉒ **新增 leg 必过审计："线在格 x 带内" = 该轴线禁穿该格 z 带**（gate-226 v3.21/v3.22 两犯）：B2 的 sand(16,-16) 格 x 带 = [16,17)——任何 x∈(15.7,16.3) 的竖向线穿过其 z 带 [-16,-15) = 碰撞（玩家 AABB x 带与格 x 带重叠 0.4m+）：v3.21 修 x15.5 线时新增的 4m 北腿又放回了 x16.5（= v3.19 的合法形——v3.19 从 x15.5 横向入 stand 故 x16.5 线只走 z-14.5 一段不穿 z 带；v3.21 的新 detour 把 x16.5 线延到了 z-18.5→-14.5 = 穿带）→ 审计捕获。**纪律 = 每条新增/修改 leg 逐条过碰撞审计（含时序 intact 判定），"抄旧版合法形"须核对其前后文（approach/exit 不同 = 同一线段合法性不同）。**
- **皇宫 guide authoring 十三坑（PITS 416，门 225 v3.35.0 V3-16d ⑦ 皇宫）**——① **creative scene = 入场飞行（applySave setFlying(true)，V3-11a）+ 飞行 toggle 的三段诊断链**：**根因**：scene creative=true → 载档即 fly ON（"a creative's load's flies" = G toggle 的孪生）——**任何 creative scene 的 demo 开场飞行态是隐含前提**（v6 实证：墙段「地面」walk 实际 airwalk 7.12 b/s = +0.89m/1m leg 累积 15m 漂移 → 绝对 aim 偏 → stray 网格 + 期望格 2/138，f~7200 autosave 快照 player (23.09,-2.3) vs track (7.5,0.5) = 超台缘 x20 飞出平台）。**v4 链**：入口 Space 双击（4f = 276ms，solo 墙钟窗 0.3s——120s autosave【kAutoSaveDefaultSeconds 默认开，v12 config 无 save 节】的帧 stall 跨 tap 对即 flake）侥幸入窗 = toggle fly OFF → 墙段地面 92/92【"v16c 地面域"实证 = v4 侥幸面】→ 塔段 fly_up 双击 @785.6s（780s autosave 后 5.6s）flake = fly 保持 OFF → 17f「飞行」hold 按 4.3 = 1.22m/2m 段 + 地面仰视 t3/t4 几何不可能（eye 55.62 < t2 顶 y56）= 塔 0/8 + 地板 0/38。**定案（v7）= 飞行 ON/OFF 全走 gamepad B 单按**（kDemoSyntheticGamepadWhich 1 + SDL_GAMEPAD_BUTTON_EAST 1 → mapGamepadButton → FlyToggle：无窗、无 jump grant、sim 帧确定——demo pacing 与墙钟解耦【sim 帧恒 1/60 dt，stall 只延帧不改 sim 时长】，唯一墙钟敏感面 = 双击窗，B = 结构性免疫）：入口 B @f20（fly OFF）+ 4 处飞行 toggle；timeline 词表拒 gamepad（author v1 = 键鼠）→ dmo 后贴 side-car（⑥）；帧停 f1075 地面域验证 x -0.014m。② **飞行校准 = 7.12 b/s 实测（名义 6.88 = walkSpeed×kFlySpeedMultiplier）**：17f hold = 2.0112m/2m 段零累积——飞行 v 由 isDown 直设（无注册欠程，区别于走路 +2 margin）→ hold = round(d/FLY×60) 自锚定，误差 ≤0.03m/段；垂直 kFlyVerticalSpeed 4.0 b/s 精确（65f = 4.33m，无 jump 0.33 = 脚 58.33 眼 59.95）。③ **脚手架 step-up 链 = 死路（飞行悬停放定案）**：S2 楼梯格从任何可达位都放不了（站 S1 顶时玩家 AABB 恒与 S2 格 z 带重叠 → canPlaceAt 静默拒收）+ 角落 tie aim（x-cross 与 y-cross 同 t，±0.1 偏移翻转 DDA）+ creative 30f 即挖连锁（duration 0 每挖掘帧瞬破 = hold 连挖 2 深洞穿平台卡巡视）——全砍；t3/t4 = 飞行悬停（脚 58.33 > t4 顶 y58）aim 目标 t2/t3 **顶面**（aim 点在面平面上 → 命中与眼高/横移无关，8 aim 逐射线核证，眼 59.95 vs 60.3 鲁棒）。④ **帧停诊断法**：--frames 钉 beat 后 1-20f + --save 读 journal diff vs 场景 = 该帧地面真值（终态 diff 区分不了「没放过」和「放过又被破坏」）；**autosave 陷阱** = 中途覆写 save 文件（~120s 节拍）——只认收尾 "World saved" 行的档。⑤ **scene inventory/inv_grid 严格对象形**：slot = {"count": N, "item": "name"}（空槽 {"count":0,"item":""}）——存档 strict parse 面，字符串/数组形点名拒收；mk_scene.py 的 slots 三元组 [slot,item,count] 展开须守此形。⑥ **dmo 后贴的字节 parity 纪律**：demo_fly_patch.py 复刻 game gzipEncode（pinned 10B 头 1f8b0800000000000003 + raw deflate level 6/mem 8 + CRC32/ISIZE 小端）+ Json dump（键排序 + compact 分隔 + 整数 double 整写 + 短回环其余——本 dmo 值域内与 Python repr 恒同）；**no-op 自校每次跑断言字节恒等**（zlib/JSON 漂移 = loud fail 非 silent）；插入保文件序（base = (frame,action,part) 稳定排序——down@f 与 up@f+1 各插**自己帧**的首位，共享 index 会让 up 落在同帧 no-op wheel 前 = 乱序破 frameBegin 前缀和）。⑦ **demo 玩家通道 = 纯注入（用户活动在机免疫）**：m_input 不 pump SDL（仅 audience 通道 m_audienceInput = orbit/wheel 变速/C 视角/ESC 暂停 = 渲染面）→ 回放对物理鼠标/键盘零敏感；**唯一例外 = 帧节奏**（vsync 抖动影响墙钟双击窗 = ① 根 + fps ≥10 下限）。⑧ **checker stray 判定 = 名称比较非存在性**：「不在场景即 stray」漏 air→block 替换（场景有 air 条目、存档变 block = 同名格不同物）——stray = 存档格名 ≠ 场景格名（y≥50 带）+ 平台完整性检查（y50-53 平台石被挖 = creative 连锁坑的终态签名）。
  ⑨ **飞行 aim 的双坑（v7/v8b 各 0/8 实证）**：(a) **kReach 面**——aim 点在目标面上 = 几何正确 ≠ 射程正确：B tap 无 jump 0.33 = 眼 59.95 时 8 aim 全 4.12-4.15m > kReach 4.09 = 静默 0 放置（v4 侥幸版含 jump = 眼 60.28 = 4.05m 内，差 0.33m）；**hover 高按射程反解**：脚 57.0（45f 升）= 眼 58.62 = 8 aim 2.2-3.0m 余量 ~1m。（b) **track 的飞行高度 = 隐形坑**（v8b：射程修了仍 0/8）：builder 的 Guide 追踪（self.y）不随飞行变（fly_up 只发 space hold 不更新 y = 54）→ 飞行中的 look_point/look_at 的 pitch 从**地面眼 55.62** 算（应 58.62）→ SW t3 的 aim 变成**仰视 +0.29 rad**（应俯 -1.12）→ 射线朝天上飞 = 射程内无 solid = 静默 0 放置（dmo 事件实证：dy -76.8px 仰 vs 修复后 +354.3px 俯）。**纪律：飞行段的 track 须同步 y（fly_up 尾 g.y=57.0 / fly_down 尾 g.y=54.0）+ 飞行 aim 的 dmo dy 符号 = 俯为正**（pitch 修正 dy=+ = 视线下降）。
  ⑪ **行走漂移 = fps 函数（reg loss 1.6-2.4f/16f leg 变）+ 地板线 0.1-m AABB 裕量死局**：WALK_STOP_MARGIN=2 按 reg 2.5f 标定（16f leg 实走 0.97m）——实测 reg 随帧节奏变（14.5-fps 单跑 ≈2.3-2.4f → +0.01-0.02m/leg；6.3-fps 并行跑 ≈1.6f → +0.036m/leg）：门 fps 下 38-leg 地板累积 +0.2m 即破东列 0.1m 裕量（line x13.5 AABB 边 13.9 vs 目标带 x14：v7 +0.21 漂移 = 0/7 canPlaceAt 静默拒）；低 fps 下 +0.5m 漂穿越格宽 = 北 x3 的 aim 落 x4（x4 占位后 x4 beat 拒 = x3 永缺——帧停实证 (4,54,-10) 在 x3 RMB 后已存在）。**纪律：放置线对目标格带的 AABB 裕量 ≥1m（2-m aim 内圈线：东列 x12.5 定案）+ 漂移按门 fps（单跑 14.5）估算非并行 fps**（并行帧停 = 漂移放大 2× 的诊断工具，非门节奏）。
  ⑩ **游戏窗焦点 = 用户在机的演示臂杀手（v7 冻结 + 截断实证）**：用户在机时游戏窗可成 _NET_ACTIVE_WINDOW → 击键直达 audience Input：**ESC = demo 暂停**（still 分支：sim 冻结 m_demoFrame 停走 = player 冻结 + yaw 冻结 + W/RMB 全不应用的精确签名，非 panel/pointer bug）+ 窗口关闭 = 截断（**rc 0 + "World saved" + "shut down cleanly" 的假健康**——无 "Demo replay finished (N frames)" 行 = 截断，臂作废）；"Pointer captured" 行出现在 timeline 无 LMB 的帧 = 用户点击窗口的面（audience 面，无 sim 影响）。**防护 = isolate_win.sh**（游戏窗 _NET_WM_DESKTOP → 用户桌面之外的桌 4，映射后 4s 移窗；S1 的 679×744 base19 几何留常桌 ~6s 暴露可接受）+ **每臂 grep "Demo replay finished"**。
  ⑫ **走线在墙体内 = 墙 1-m 厚双向带（v9 + v10 双门内捕获：两条"绕行"线都是墙隧道）**：v9 NE 走线 z-10.5：t1 北墙 (x,54,-11) 占 z[-11,-10) × y[54,55)——走线 AABB z[-10.9,-10.1] **在墙 z 带内**（0.8-m 重叠）+ 脚 y[54,54.8] 在墙 y 带内 → x 方向"0.1-m 裕量"无意义（墙 x 带连续 x2..16，AABB x 宽 0.8 恒在内）= 整条 16-m 走线 = 墙隧道（卡死 → 后续 NE/SE 塔 aim 偏 14-m 全失效 → 级联出平台地形）。v10 "修正" z-9.0 绕行 = **同族孪生**：AABB z[-9.4,-8.6] ∩ 东墙 (15,54,-9) z 带 [-9,-8) 0.4-m 重叠 + 脚 y 带重叠 → 16-m leg 卡 x14.6 → NE/SE 0/4 + 出口/tour 从卡死位级联出平台（终位 (-10.82,53,2.41)）。**根律：内圈任何 z 线 +X 走必撞东墙 x15（x15 连续带 z-11..-1 全封）——环内只有 0.1-m 墙线（x0.5/x16.5/z0.5，92/92 实证）与四角点安全；跨角走线必须出环**。绕行线三轴核（v11 定案 z-12.0：北墙 z 带外 0.6-m / 平台北缘 z-13 外 0.9-m 支撑 / 端头 x0.5+x16.5 = 实证墙线）。对比安全例：x0.5/x16.5 线 vs 墙 x1/x15 带 = 线在墙 x 带外 0.1-m（AABB 0.4 < 0.5 半厚 = 出带）✓ 92/92 实证——**"线在墙带内 vs 外" = 0.1-m 裕量与 0.4-0.8-m 重叠的天壤之别，逐线三轴核，一条 z 线要核北墙 + 东墙两面**。
  ⑬ **终态 checker 的集合成员核对齐元数（v8c 起 6 版假阳性）**：stray 判定拿 save 的 3-tuple (x,y,z) 去比 4-tuple (x,y,z,name) 的期望集 = 恒 not-in → 皇宫 100 格全列 "stray"（v11 100/100 实为 PASS 却打印 FAIL，靠肉眼滤"负 x 族真 stray"才没误判）；修 = 期望集先投影 {e[:3]} 再比。**纪律：同一文件里两种形状的键（坐标 vs 坐标+名称）做成员核对齐元数，或统一用投影后的坐标集**。 （门内补记：pkill -f 自杀——kill 命令行含 pattern 时 pkill -f 匹配**自身 shell 包装** = "Killed by SIGTERM" 假象；pgrep -f 同 pattern 自匹配假 "still alive"；kill 后验证用 `pgrep -x tokenmine` 或独立 pid + 二次确认。）

- **guide authoring 三批七坑（PITS 415，门 224 v3.34.0 V3-16c ③
  房子+床）**——① **场景出生点与 prepared 容器格 xz 重叠 = 静默
  顶出**：scene player (0.5,54,-2.5) 与 table (0,54,-3) 同 xz 带
  → 载入把玩家**顶到容器顶 y55（无任何点名日志！）**→ track 的
  y54 眼高全偏 + 开表 RMB 打空在石顶放 stray + `close_panel` 的 E
  边沿**开起 inventory**（玩家物理冻结 + 指针释放）+ 其后的
  `capture()` 无效（panel 开时 LMB = 面板点击非捕获）→ 11 panel
  problem + 下游全死。纪律：场景 spec 的 player pos 不重叠任何
  solid 格（含预置容器）；**顶出无日志 = 取证盲点**——probe 位姿
  第一手（feet y 非整数带 = 顶出/坠落信号）。② **地面眼 y55.62 <
  y56 = 二层侧/底面截断**：低于二层顶（y56）的一切屋顶顶面 aim，
  射线 y56 crossing 落在二层墙 xz 内 = 命中侧/底面 → middle 槽
  stray（(x,55,-5) 填充）/ 已占拒收。屋顶可行面谱 = elevated 眼
  （y57.62）顶面 + 已放 roof 链 ±X 面 + 门缺口列 middle +Z 仰面
  （y56 crossing 须落 south 空格）；**门缺口列（x3 两层全 air）=
  唯一可同时站立 + 仰面放南行的站位**。③ **坠落腿的 W-hold 覆盖
  坠程 = 漂 0.5-0.8m**：16f hold 覆盖整 2m 坠（~20f）= 坠中 5-7f
  的 W 漂 0.35-0.5m + 屋顶 walk z stop 0.3 过冲 → 落点带 0.7m →
  下游挖位/aim 全偏（S1/S2 未挖 = C7 门链卡死；aim 上树
  leaves）。纪律：**hop 化**（8f W 提前释放 + 自由坠无 W 无漂）×4
  段收紧落点带 ±0.3，挖 = 落点原位。④ **长 walk leg 损耗
  0.4-0.5m（accel + stop margin）**：3.1m leg 实停短 0.46m → 下
  游 +X leg 的行 z 落进一段墙 z 带（0.1-0.3m 重叠 × 0.01m x 重叠
  即 clamp）→ 整链卡 x1.7。纪律：长 leg 目标过补偿（z-2.4→
  z-1.8）+ 终点 leg 用头位 clamp 收口（门停 = 二段北墙头位
  z-4.7 鲁棒）。⑤ **屋顶 walk 的 z stop margin 方向不定
  （0-0.5m）**：链面 aim 的 y57 floor-crossing z = z_eye +
  1.62×dz/dy —— 边距 1cm = 1cm 生死（同形 aim 两次踩 floor
  stray (4,58,-6)）。纪律：aim 陡化（dz 加大 + aim y 抬高）=
  crossing 偏移 0.84→1.19m，全 z 带 19-25cm 边距。⑥ **场景
  journal 容器态三处同步**：移/增容器 = blocks 条目 + tables 条
  目（per-block 网格）+ 该格 air 条目移除——同格重复 = init
  "duplicate block" 拒收；tables 缺块 = "save 'tables' has an entry
  at (x, y, z) which is not a crafting_table block" 拒收。
  mk_scene.py 需 tables/furnaces 透传（16c 新增）。⑦ **gzip 场景
  资产 Python 直读 = UnicodeDecodeError 0x8b**（PITS 386 先兆的
  16c 复踩）——gate 脚本/probe 一律走 gate_compare.load_save 的魔
  数探测。
- **guide authoring 二批四坑（PITS 414，门 223 v3.33.0 V3-16b ⑤⑥）**
  ——① **f0 捕获点击的 hold 尾部 = 挖掘**：5f LMB（down f0/up f5）
  = f0 捕获（!locked 分支 return）+ f1-f4 **locked 挖掘**——起姿射
  线穿硬度 0 作物（wheat 1..7 全硬度 0）= 无声瞬破 3 株（f60 无
  demo 对照跑完好 vs demo f300 缺株 = 二分定位；16a pilot 起姿朝
  树 = 硬度 2.0 无瞬破故未暴露）——**capture() 定案 2f**（down f /
  up f+1 = 零 locked-mining 帧，场景起姿任意安全）。② **scene
  journal 同格重复**：平台石 y53 + farmland y53 同格双条目 = init
  点名 "duplicate block edits"（存档 strict parse 面）——挖洞再铺。
  ③ **1f vs 2f tap 的硬度 0 连锁**：每挖掘帧 = 射线首 solid 瞬破
  （duration 0 当帧 break）：4f tap 顺破 2 株 + **f3000 后年轻麦
  全熟（帧锁定 360 拍/级 roll）变硬度 0 = 射线后方也瞬破**（wheat_1
  混入库存污染合成节奏 = h1 wheat_1×3 实证）——作物 tap 定案
  **hold=1**（1 破帧 = 恰 1 破）；硬度 > 0 的块 4f tap 无连锁
  （续帧 < 破碎时间）。④ **perf A/B 的 cwd 陷阱**：`cd A && cmake
  --build A; cd B && ...` 后 `;` 接的 run 若不带显式路径 = B 的
  二进制——旧树臂误用新二进制且 banner 同版不可辨（两次 v3.32.0
  输出同值 = 假 A/B）——**perf 跑显式全路径 + 独立 cwd**（本门旧树
  臂重跑才入档）。
- **authored guide demo 编写十九坑（PITS 413，门 222 v3.32.0
  V3-16a 扩展指导 demo 族 pilot ④）**——① **demo 须初始 LMB 捕获**：
  首事件 = 帧 0 的 LMB tap（指针锁定 = look/面板 E 的门；未捕获的
  LMB = 纯捕获不挖掘——f0 缺捕获 = 全 demo 面板打不开）。②
  **closePanelFor 不重锁指针**（开面板释放 = 设计）：关面板后的
  世界动作（RMB 开容器/放置/下一 E）须先补捕获点击——Guide DSL
  `close_panel` = E tap + 25f 后 capture 合成。③ **look 符号**：游戏
  `yaw -= dx*sens`——+dyaw 的转向要发**负** dx（`dx = -dyaw/SENS`）；
  sweep/look_rel 首版符号反 = 全 demo 视角反打（f500 探针 yaw +0.3
  vs 追踪 -0.3 对称暴露）。④ **硬编码帧 × 动态行走重叠**：P2 的
  860 硬编码帧 vs P1 折线延长 = look 在 walk hold 期间发射 → 玩家
  沿旧 yaw 走 5m 乱闯（截图树挡路实证）——beat 一律 `f = g.cursor`
  动态链。⑤ **斜行子轴分量被物理丢弃**：45° 走 = 4× 帧损耗（子轴
  碰撞消解逐轴量化）——全部行走轴对齐（leg 断言 |dx|<0.05 ∨
  |dz|<0.05）。⑥ **walk_polyline 须同步 self.cursor**：局部 f 走完
  不回写 = 下一 beat 从旧 cursor 起步（与 walk 重叠的根）。⑦ **hold
  注册损耗标定**：23f→20.6 / 15f→12.8 / 103f→100.4 有效帧 = 每次
  hold 起始 ~2.5f 不动——stop margin +2f → 实际短 0.03-0.11m（格内）；
  追踪模型 = 精确角点到达（相对瞄准吸收短差），**非**按 emit 帧满推。
  ⑧ **放置瞄地面非块中心**：瞄块中心射线飞 0.5 过 → 落邻格（表放到
  (4,-7) 非 (5,-7) 实证）——`place_at/look_ground` 瞄顶面点。⑨
  **绝对格瞄准对漂移零容错 → 相对瞄准**：`place_ahead/open_ahead` =
  面朝方向 1m 前（目标随玩家移动：±0.3m 漂移同格；r26 时代 3m
  tracked 漂移 = 放置全败根）。⑩ **行墙挡横向视线**：从 (7.5,-9.5)
  瞄 x4 的射线穿 (5,54,-9) 格 y54.7 = 打错块（x4/x9 漏挖实证）——
  逐格 1m 正北贴线挖（射线只穿空气 y55 格 + 目标格）。⑪ **磁吸衰减
  (1-d/2.5)²**：2.2m 掉落拉力 0.15 m/s² 收集不了（6 掉落留地实证）
  ——收集线 = 1.0-1.5m（z-9.5 贴线 vs z-10.5 隔线）。⑫ **工具态决定
  破碎时长**：砂裸手 0.75s（45f）≠ 镐 0.375s——P2.5 手持是木头
  （h0）不是镐（P8 才造），0.7s hold 差 3f 不碎（TEMP-LMB 瞄准
  全对纯时长不足实证）。⑬ **续挖穿平台（PITS 7 延伸）**：hold 余量
  须 < 下方平台石破碎时间（石 0.56s/34f：余量 ≤0.4s；砂裸手余量
  15f < 135f ✓）——stone 1.0s / ore 1.4s / wood 3.3s / sand 1.0s
  定案带。⑭ **mobs-on config 下镐误击**：生成动物入准星 = +2 melee
  耐久（15 vs 11 实证；targetMobFor 只匹 MobEntity 非掉落物）——
  demo E2E 用 mobs-off config（与 scene 基线一致）。⑮ **furnace
  面板的共享 36 格**：resolver panel id 0（inventory）的开态检查须
  含 Furnace + 其格几何 = **FurnaceLayout.slots**（≠ InventoryLayout
  位置——三面板同 36 格不同 rect）。⑯ **base19 锚 = f60 非 f900**：
  时钟 10:50 反解 t=0.2517（f≈43-60 首稳帧）；900f 跑 = 15937px 假
  DIFF（太阳/树冠/时钟位移，旧树同形 = 环境面排除）——S1 锚协议
  帧数从阶段文档取，勿从性能臂借（900f 是 PERF 窗数）。⑰
  **`--frames` 须 = demo 长度 + ~500**：finished-panel 跑到 cap
  （28000 = 白等 4.5 分钟实证）。⑱ **场景 journal 同态移除**：破块
  后与 worldgen 同态的格从 journal 消失（行石破 = 终档查不到 =
  正常）——断言走「终档 ∪ 场景」差集非单档枚举。⑲ **scene 资产
  完整性约束**：空槽存档形 `{"item":"","count":0}`（36 条）/
  inv_grid 恰 9 条 / 火块↔fires 条目配对（clear_entities 只清
  entities 不清 fires）——mk_scene 手术按存档 strict parse 回灌
  验，幂等（双跑字节恒等）。
- **gzip 容器可钉 / zlib 宏缺失 / 双跑 RAW 适用域（PITS 385，门 191
  V3-7 存档 gzip）**——① **zlib 自带 gzip 封装（windowBits 16+15）
  的 MTIME/XFL/OS 字节随 zlib 版本/发行版漂移**：确定性一级纪律要求
  同 payload 逐字节可复现 → 必须**手写容器**（固定 10B 头
  `1f 8b 08 00 00 00 00 00 00 03`【FLG=0/MTIME=0/XFL=0/OS=3】+ raw
  deflate【deflateInit2 windowBits=−15】+ 自算 CRC32/ISIZE 尾），
  且解码侧同 10B 头**逐字节全钉**（系统 gzip CLI 产物的真 MTIME =
  点名拒收，不静默容忍——机器生成文件纪律）。② **本机 zlib 1.3.2
  的 zconf.h 缺 `Z_DEFAULT_MEM_LEVEL` 宏**（上游 zlib 有，发行版
  裁剪；`#include <zlib.h>` 后引用 = 编译错实证）→ memLevel 用命名
  常量 `kSaveGzipMemLevel = 8`（= zlib 文档默认档）钉死，勿依赖该
  宏。③ **存档双跑 RAW 逐字节恒等的 E2E 适用域 = 无 real-dt 字段
  漂移的场景**：demo 区场景的 `fires[*].remaining`（硬规则 8 实火
  real-dt）必漂 = 既有 savenorm 剥离族（PITS 244/P56）——门 S1 口径
  = savenorm EXACT + 头 10B 钉 + 单测容器恒等（`SameInputYields-
  IdenticalOutput`），勿把「双跑 RAW 恒等」断言在有火场景当门标准
  （会假红）。
- **手柄实机验收三坑（PITS 395，V3-8a 11-06，用户山湾克隆
  045e:028e）**——① **SDL3 的 BUTTON/AXIS 事件须显式
  `SDL_OpenGamepad` 后才投递**（SDL 3.4.18 实机实证：PRE-OPEN 零事件 /
  POST-OPEN 全到，两段探针 = /tmp/opencode/gamepad_demo）：
  `GAMEPAD_ADDED` + 名字无 open 也有（"Gamepad connected" 日志正常）=
  **connected ≠ 可用**——门 193 合成事件单测永不暴露此 = "实机验收归
  用户"的结构性缺口。修 = V3-8a（d5a5ea6）：ADDED + open（失败 WARN
  点名、跟踪态保留）/ REMOVED + close + `gamepadOpen()` 诊断 getter +
  1 新测；诊断纪律 = 手柄"连接"日志正常 ≠ 输入通道正常，必验按键事件
  行。② **SDL 打开 evdev 节点失败只静默返 NULL**（首案 "Unable to open
  /dev/input/event15" = 用户不在 input 组）：旧代码不 open 不报错 =
  "连上但无反应"日志零线索——SDL 边界 NULL 返回必点名
  `SDL_GetError()`；排查先跑 `id -nG | grep input` +
  `ls -l /dev/input/by-id/`。③ **克隆件：未 open + 按键 = USB 自断**
  （~6 s 周期、每次全量重枚举 which 递增、dmesg = `USB disconnect` 在
  先 xpad `-19` 在后 = 设备先消失非驱动 reset）——**四象限实证**：未
  open+静置 = 稳（实验 A）/ 未 open+按键 = 周期断（游戏 + demo#1 open
  失败态）/ open+按键 = 5 分钟稳（demo#2）→ open 状态 = 判别变量；
  机制（xpad 输出报告流 × 克隆固件）未实证 = 记档。误诊记录：
  `wine control` 可用 ≠ 游戏可用（Wine 不走 SDL）；A/B 双机混淆（内核
  层检查全在 A 机、现象在 B 机）+ TLP/autosuspend 首嫌被实机数据推翻
  = **硬件问题排查先钉死"现象在哪台机器、哪一层"**。
- **portal 框几何三坑（PITS 386，门 192 V3-1 Phase A 门框）**——①
  **点火瞄准 = 面法向相邻格方向**：框内 air 与 obsidian 环共面（单格
  厚），射线穿过内 air 先命中环块的**面**——命中面法向的相邻格必须是
  框内 air 才点火（aim 环格朝框内的面）；瞄准环格外侧面（法向邻格 =
  框外）= 机制正确地无反应（门内首跑假"失败" = 瞄准点选在外侧面
  （−1,55.5,−2.5）而非内侧面（0,55.5,−1.5）；aim 点 = 环格朝内面的
  面上点，不是内 cell 的"格中心"）。② **站入位置 cell 索引 vs 格中心
  差 0.5**：框平面 z=−2（cell 索引，跨 −2..−1）——玩家脚 z 须 ∈
  (−2,−1)（格中心 −1.5），写 −2.5 = 前格（z=−3）= 与 portal 零重叠
  （无倒计时 + 坠地假"物理异常"；门内首跑实证）。③ **V3-7 起门脚本
  读存档必须过 gzip 魔数**：场景 builder / 终档断言直接 json.load
  落盘档 = UnicodeDecodeError 0x8b（魔数第二字节）——gate_compare.py
  load_save 同款探测（raw[:2] == 1f8b → gzip.decompress）；场景文件
  手写明文仍可（零迁移），但 30f base 档是 gzip。
- **g139 插桩器锚点随调用点形态演进（PITS 387，门 194 V3-1 Phase B）**
  ——Phase B 的 DimCtx 参数化改了 update() 的 drain 调用点（collectLit
  Columns(); → collectLitColumns(overworldCtx()); + nether 分支）→
  `tools/g139_instrument.py` 的 STREAMING 锚点 loudly-fail（PITS 317
  "锚点断裂 = 失败不静默" 纪律按预期触发，非 bug）。修法 = **插桩器
  加双形态锚**（新形态优先匹配，旧形态保留 = 旧侧树可重建），随版提交
  入仓；每个 perf 树用**自己 commit 的插桩器**（git archive 含
  tools/）重建 = PITS 317 纪律的自然推论。FLUID 锚（m_world 调用形）
  在 Phase B 后仍唯一（nether 调用 = *m_nether.world 异文）——改
  调用点形态前先 grep 全部 g139 锚点核一遍。
- **REJOIN 快照面 + 幽灵/renumber/accept 节拍 + journal live-diff +
  respawn 0.5-y 八坑（PITS 412，门 221 v3.31.0 V3-12c2 断线恢复 +
  format 33）**——① **Json(bool) 指针陷阱**：`Json x = obj->find("k")`
  （const Json* 未解引用）= 隐式 bool 构造 → 后续 .at()/.find() 变体崩
  "std::get: wrong index for variant"；一律 `*obj->find("k")`（本会话
  test_durability 首踩，re-pin 族系统性排查）。② **legacyShape 改形不
  改 format 键**：33 format + legacy root 形 = 假 lie（"format 33 must
  not carry a root 'player'"）——当前 format 的负向测试必须走
  withPrimaryEntry（entry 级，format 保 33），legacyShape 仅用于降级
  声明 ≤32 的测试。③ **respawn int-cell 丢 0.5-y**：format 28 的
  int cell triple + bedSpawnPosition 还原对**非 cell-center 值**（net
  spawn 位整数 y = 地面顶）丢 0.5（host c1 spawnPos (4.5,52,0.5) →
  档 (4,52,0) → client 还原 (4.5,52.5,0.5) = hash player1 分歧根）；
  format 33 改精确 float triple，≤32 保 int cell（per-format 解析分
  支 + 测试 legacyShape 重编码 floor）。④ **removal 的 slot 重编号破
  旧客户端**：compact erase 使 slot 移位 → 已有客户端 ring 越界写
  （3 玩家帧 states 写入 2 行 ring = 堆破坏 → 后续 segfault）+ N 增长
  不知情 → 必须 **Join/Renumber CTRL 广播**（行随玩家移、输入历史跟
  走、无冲洗）。⑤ **中会话 accept 节拍**：barrier 停滞的 host 不再跑
  per-frame accept → backlog 连接等 15s（门内实证）——**listener fd
  入 barrier 的 select**（停滞期也 accept）。⑥ **client renumber 必须
  跑 100% drop**（调 netRemovePlayer 非裸 erase）——裸 erase 只 host
  drop、client 无 → ents 分歧（门内实证 c1@420）。⑦ **net 主机载多玩
  家档 = stale 幽灵 → slot/m_nets 错乱 → segfault**：重启后存档的其
  他玩家连接已死、slot 1.. 无连接但占位 → 新客 netAddPlayer(1) 覆写
  幽灵 + m_nets index=slot-1 映射破 → **net 主机（m_args.listenPort
  != 0）抑制幽灵**（玩家集 = {自身}+{新连接}，与 solo 档 host 等价；
  重连者 = 新体 D25，其旧物在 removal 的 100% drop 已在 entities 可捡
  回）。⑧ **feedJournal 须哈希 live-diff**（journal ∪ retained 对生成
  参考的 diff，journalDiff 单线程）非 journal 原始 cell——rejoin client
  回填 journal = 文档 cell、host live journal 含回滚编辑的幽灵 cell →
  原始 cell 集合不等（门内实证 journals 节分歧）；retained 本身即 diff
  逐字入。环境面：本机 Mesa GL init ~10s 恰超 host 10s 首客窗（竞态，
  host+client 同起或 client 迟 2s 入窗）；多进程负载下 client 首帧
  worker 饥饿 15s（PITS 388④ 独占纪律，门臂串行）。

- **accept 窗单次 break + ms/s 混用 + 客户端全槽体 + E isLocal 门
  + typed 'e' 截断 + Mesa 读回竞态 + WM 几何噪声 + 尾帧 broken
  pipe + 屏障 min 水印九坑（PITS 411，门 220 v3.30.0 V3-12c1 大厅/
  聊天/N 泛化/心跳）**——① **accept 窗 250ms 静默尝试单次即 break**：
  首客后窗内无新客的第一次静默 accept 就关窗 → c2 ~1s 后连接 =
  refused 实证；修 = 静默尝试**截止前重试**（`now - windowStart <
  3s → continue`），窗纪律 = 首客 10s + 3s 窗 + WELCOME 窗后统一
  flush（同 N = lockstep 前提）。② **首客 accept 超时 ms/s 混
  用**：`kNetStallTimeoutSec`（秒）直接传给 startHost 的毫秒参
  数 = "no client in 10 ms" 实证；纪律 = 超时常量单位入名（Sec/
  Ms 后缀）+ 传参处显式换算。③ **客户端 netAddPlayer(1) 硬编
  码**（12b 双人形）：N>2 下 slot 2 客户端缺自己的体（localPlayer()
  越界 SIGSEGV）+ 客户端只模拟 2 玩家 vs 主机 3（f0 哈希 desync
  孪生）——修 = 客户端**全槽** netAddPlayer(1..n-1)（lockstep = 每
  机模拟每玩家，player 0 = 主机体 = 各机本机构造）；纪律 = 人数
  泛化时逐处 grep 硬编码 slot。④ **E 面板 isLocal 门 = 主机玩家
  面板 desync**：12b 的 `isLocal &&` 门让客户端忽略主机玩家的面
  板边沿（主机按 E 暂停 player 0 物理，客户端不暂停）——f570 哈希
  点名实证；修 = **E/ESC 边沿对全部玩家处理**（边沿 = 属主机物理
  按键经捕获中继全机对称）+ 窗口/声音动作 **localOwner 自门**
  （`&p == localPlayer()`——远程玩家的面板状态是 sim，其窗口动作不
  碰本机指针/文本输入/声音）。⑤ **typed 'e' 开面板截断消
  息**：聊天打字含映射键（'e'=E 面板）→ 面板 open 动作关 SDL 文
  本输入 → 后续字符全丢（"hello gate"→"he" 实证）+ 键边沿进 sim
  （desync 孪生）；修 = **Input 打字抑制**（可打印域 0x20..0x7e
  在 owner 机 FrameState 捕获前本地吞，ESC/Enter/Backspace/功能键
  存活；抑制旗 on 时清 held 键防卡键）——纪律 = **文本输入期一切实
  键边沿必须在捕获前裁决**（表现/模拟二分在 Input 边界做）。⑥
  **Mesa 无头前缓冲读回竞态**：3 进程并行 load 下偶发截图 = 纯彩
  块垃圾帧（进程轮换波及，单批必有一中）——**权威 = net hash 行 +
  savenorm**（垃圾帧批次哈希/存档全绿），截图 RAW ×2 取各进程干净
  批次；环境面非代码缺陷，不修（前缓冲语义 PITS 388⑧ 不变）。
  ⑦ **WM 平铺几何噪声**：3 窗并发 tiled 尺寸各异（679×245 vs
  679×744）打截图 RAW 面——门臂 config 用 `resizable=false` 钉
  1280×720（D19 requested parity 的截图延伸；base19 锚 = solo 窗
  口不受扰）。⑧ **尾帧 send vs 对端干净退出竞态**：双方同
  --frames N 终帧，主机 frame-limit break 先关 socket → 客户端最
  后 INPUT send = broken pipe ERROR 噪声（模拟已完成 = 无害）；修
  = finalFrame 容错（F+1 == frames 的 send 失败 = 干净退出）。
  ⑨ **屏障 anyProgress 死锁形**：stall 检测用「任一远端达标」基准
  → 健康同伴持续进展遮死者的静默 = 最滞后永不移除永久阻塞；修 =
  **min 水印进展基准**（最滞后者的水印 10s 无进展 = 移除，移除后
  重基准）。- **client 环槽偏 1 + 主机快跑屏障 + RST≠FIN + WM 平铺 + uiScale 时
  序 + seed 豁免 + 无火种子 + --new 净主机 + 起始库存 per-session
  九坑（PITS 410，门 219 v3.29.0 V3-12b 2 人多人 PoC）**——① **lock-
  step 环槽 store 偏 1**：主机侧客户端 INPUT{f} 存 f%3 正确（消费帧
  f+D 的读槽恰合），但**客户端侧收到的主机帧态（属帧 f−D）必须存
  ringSlot(f) 而非 f%3**（读槽 = ringSlot(N) = (N+1)%3，差 1 = 主机
  玩家输入晚 1 帧）——f150 哈希点名抓获（f120 前 = W 按前位差未积
  累，首哈希违例在动作后第 3 个哈希窗）；纪律 = **环槽写读对称性
  用消费帧验证**（写 slot 的帧 X 必须被读 slot 的帧 X+D 消费）。②
  **无头主机快跑吃未发输入**：主机 55fps 跑赢客户端 0.3s 启动偏斜
  → 消费客户端 ring 冷零 = 静默 desync 根；修 = **lockstep 屏障**
  （主机 pre(N) 等 INPUT[N−D] 水印达标，waitPacket 10s 点名超时；
  因果链 N−D < N 无死锁）。③ **客户端干净退出 = TCP RST 非 FIN**
  （进程退出时缓冲区有未读数据 = 内核 RST）：主机 send ECONNRESET
  原当致命 → 会话死；与 poll EOF 同形 = 移除 player + solo 续跑。
  ④ **WM 平铺竞态打 window parity**：无头双窗被 WM 各自平铺（679×
  744 vs 1280×720）= 环境噪声（PITS 388 族）→ parity 改 **config
  请求几何**（requestedWidth/Height，D19 记档）。⑤ **HELLO 的
  uiScale 时序**：client 握手先于 buildScene（种子权威要求）→
  m_uiScale 未设 = 0.0 误拒 window parity；改 config 直读
  （uiScaleFromConfig）。⑥ **world.seed 入 simConfigHash = 误拒**
  （client 本地 config 种子 ≠ 主机 --seed；WELCOME 种子 = 权威 →
  豁免出 parity 键表）。⑦ **无输入臂跨 run savenorm EXACT 需无火
  种子**（fire 熄灭 real-dt 域，PITS 385/390 族——同种子同 run 双
  进程同序 ✓，跨 run 位差 ✗）：seed 11/22 无火 / 33/44/55 有火
  扫描定案。⑧ **--new 须 --save 卡净主机**（净会话世界恒 fresh，
  --new 无 slot 合法 = WELCOME fresh 形的 CLI 门）。⑨ **起始库存
  per-session**：netAddPlayer 空 Inventory（默认构造）= 断线移除
  零掉落静默（门臂 entities=0 抓获）；fillStarterInventory 提取
  buildScene 块共享（hotbar.json items + inventory 段）。
- **负 cell 中心 + 无蛋 ≠ 首访 + demo 死点击 + 旋转 dy 累计 +
  /tmp 路径重写五坑（PITS 409，门 217 v3.27.0 V3-10d2 召唤与复
  杀）**——① **负坐标 cell 中心 = -N + 0.5 非 -N - 0.5**（硬规
  则 1 的 floorDiv 纪律的中心侧）：10d1 的 kEndCrystalSlots/
  kEndTowerSlots 负侧中心全写成 -2.5/-50.5（= cell -3/-51 的中
  心）——晶普查走整数 cell 词表（kCrystalCells）故玩法正确，但
  箭碎扫掠 floor(中心) 在 -X/-Z 侧**静默测错格**（-X 晶箭永不
  碎）；10d2 面晶词表的单测 pin（floor == 意图 cell）首跑抓获；
  纪律 = **Vec3 中心词表入库前逐格 floor 回验**。② **无蛋 ≠ 首
  访**：10d1 生成门「无蛋 → 生成」在玩家破蛋后 60f 把龙无召唤
  复生（MC：破蛋 ≠ 复生，只有召唤复生）——门臂首跑 f381 实证；
  修 = **败亡会话旗**封闭首访门 + 召唤显式延迟（重载复位旗 =
  D6 重载读保持）。③ **demo 同帧 mouse_down+mouse_up = 死点
  击**（边沿同帧抵消——press 不落地）：点击须 ≥2 帧 hold；**hold
  续帧按新瞄准重新取目标**（创造即挖沿射线续破 reach 内下一块
  ——破晶 → 续帧自动破蛋 = 一 hold 两用，门臂据此设计）。④
  **demo 旋转 dy 逐目标累计**（mouse_move dy 改 pitch 是绝对姿
  势增量——两个同 pitch 目标之间只发 dx；门内对第二目标重发
  dy = pitch 过旋 0.16 rad 瞄准落空 1 次返工）。⑤ **门脚本的
  /tmp 路径被重写**（`mv x /tmp/x.bak` 的 bak 落源目录——/tmp
  前缀被吃 = 文件"失踪"假象 + 后续 case 串染）：备份用
  cp+rm 到显式目录（/tmp/opencode 子目录）+ 每 case 后 diff -rq
  资产完整性回验。
- **init 交叉检顺序 + 数值累加器泄漏 + demo 存档红线 + 流送依赖
  锚点 + 哨兵首帧 delta + 同帧 spawn+kill + 血条 margin + CJK
  边界八坑（PITS 408，门 216 v3.26.0 V3-10d1 末影龙）**——①
  **init 交叉检必须后置于所检子系统的 load**：dragon_breath 效果
  存在性检放在 `m_effects.loadDirectory` 之前 = 假 fail 首跑实锤
  （「breath effect missing」，效果根本未载）；wav 检走
  `m_assets.exists`（文件面）无此问题——**检对象未载 ≠ 对象不
  存在**。② **多字段共享累加器 = 缺值泄漏**：readDragonNumber
  缺键不动 out，共享 `double v` 吃上字段值（fireball 缺省吃
  breath_radius 的 2 过了 >0 配对门）——负例单测首跑抓获；纪律
  = 每读前 reset 或每字段独立局部。③ **demo 存档红线实证面**：
  replay 的 save 参考 demo 的 `--save` 被 init reset（PITS 407①
  同款机制的存档侧）= 跑完 slot 文件恒为输入副本——**demo 臂
  无终档断言**（权威 = 截图 + DEBUG 行）；canary（fresh 参考）
  不触发 reset 有退出写。④ **流送依赖的世界锚点须卸载无关**：
  raw `getBlock` 未载 chunk 读 air = 晶普查 0→6 随流送漂（假
  crystalDelta → 假 strafe + 驻坐概率漂移）+ 蛋门未载读 air →
  假复生白嫖洞；正解 = **未载 = worldgen 新鲜 = 完好**（晶不可
  在未载 chunk 破——破路径全读 chunk 态）；applyWorldEdits 走
  getOrCreateChunk 强制载编辑列 = 重载臂蛋门天然正确。⑤ **-1
  哨兵首帧 delta**：census 初值 -1 的首帧「-1→6」≠ 碎晶 = 假
  变化（strafe 触发器）——首帧禁报（`last >= 0` 门）。⑥ **同帧
  spawn+kill 漏账**：局部指针在 spawn 段前捕获 = 同帧死的龙
  不跑仪式账（蛋永不落 → f119 复生死循环首跑实证）；正解 =
  spawn/seam 后重捕获 + despawn 对**任何** dead-boss 保持（含
  ascension -1）+ 记账单收口 game pass（despawn 永不计 boss
  死）。⑦ **血条 CJK 名行 margin**：by=8 的名行 y=8−16=−8 屏外
  裁切（截图首跑实证）——margin 24。⑧ **CJK charset 解析边
  界**：`CJK_CHARSET = [...]` 尾部有意重复项 + `];` 越界匹配
  （s.find('];') 过界到别处）= raw 扫描 433 伪影（真实 430
  唯一）——插入/校验用引号正则 + 真实列表边界（`'\n]'`），
  勿按 raw >127 扫描计数。
- **demo 槽不回写 + 火脚级重叠 + 拾格带含脚下 + 遮挡首格语义
  + 下探穿固体虚空 + 截图尺寸/按住 LMB 七坑（PITS 407，门 215
  v3.25.0 V3-10c 末影人）**——① **demo 引用槽永不回写（假测量
  根）**：demo replay world=save 时 `m_args.saveSlot` 被
  reset（game_init.cpp 的引用槽红线）= 跑完读 slot 文件读到的
  **永远是输入场景副本**（yaw/pitch 恒不动的假象 → 误判
  mouse_move 无效，绕了两小时插桩）；判别 = g213 旧 demo 复跑
  （12 格不同嵌入实证 mouse_move 有效）；**demo 臂终态权威 =
  DEBUG 事件行 + 截图**，勿读 slot。② **火须放脚级（air 层）
  才有严格 AABB 重叠**：mob 脚 y53.0 站 y52 块顶——火格 y52
  与身体盒仅面接触（y=53 边界）= 严格不等式拒（inFire 永不真，
  点燃零实证）；火格 y53（脚所占地块）= 真重叠点燃。③ **拾格
  带须含脚下（dy −1）**：feet 53 的站立体下方地块 = y52；摸取
  扫描带 dy 0..2 = 纯空气层 → 恒不触发（首 probe 零 carried
  实证）；dy −1..1 含脚下才活。④ **遮挡检 = ray 首非 air 须
  == 目标格**：`hasLineOfSight` 的语义是「段内无非 air」——
  目标格自身即首非 air = 恒拒（箭撞击语义）；「mob 看得见
  块」须 `raycastBlock(eye→格心)` 首命中 == 目标格（更近命中
  = 遮挡）。⑤ **瞬移「向下首个 roomy」探针穿固体掉虚空**：
  从候选位下探到首个站得下的层 = 台地实体层之下（y45 虚空）
  → 落点 >40 距静默 despawn（门内实证：#1 f436 后消失，
  无任何日志）；正解 = 候选位本身须空旷（hasRoomAt ∧ 无
  流体）+ **16 格内 footprint 有地面**（任一 solid 支撑 =
  站立约定），过隙候选拒收；全败吞没 = 永久 DEBUG 行
  （swallowed）= 吞没可观测。⑥ **无头截图 = 679×744 渲染目
  标（非窗口 1280×720）**：aim 投影 crop 数学须读**实际图像
  尺寸**（identify）——按窗口尺寸 crop 全偏（门内 4 连踩）。
  ⑦ **按住 LMB 会挖准星所指（创造即挖）**：截图转身前须先
  松 LMB——f908 按住到 f1501 的 LMB 在 f1200 转身瞬间开始挖
  掉落物下方地板（f1203 地板格被挖、item 下坠 1 块 = 视觉
  谜团根）；timeline 纪律 = 观察段无按下键。
- **lattice 位切 int 截断 + JS 三元误写 + stale assets 再踩三坑
  （PITS 406，门 214 v3.24.0 V3-10b 末地内容族）**——① **hash 位切
  直接 int 截断 = 负值模运算**：`static_cast<int>(h >> 24) % span`
  的 `h >> 24` 最高 2^40——int 截断取低 32 位可负 → `%` 负余数 →
  参数出带（半径 -2..12 实测，单测边界断言首跑全炸）；纪律 =
  **模运算先于 int 转换**（`(h >> 24) % span` 再 cast），nether
  盐族位切同纪律普查。② **JS 三元误写进 Python 生成器**（`? :`
  语法错）——纹理生成器是 Python，函数体从 C++ 思维带过来的语法
  杂音须先 `py_compile` 再跑（md5 幂等纪律只在跑成后才起作用）。
  ③ **run 目录 stale assets 三连踩**（PITS 403② 再验）：10b 新
  biomes_end/ 未同步 g213 run 目录 → init rc 1「requires at least
  one biome」= fail-fast 按预期工作（非 bug）；每版资产面变更后
  run 目录 rm -rf + cp -r 重建 + 新目录存在性 grep 回验。
- **场景手术先探地形 + shader 无光分支双 floor + GCC-16 假阳性结构
  隔离 + 存档伪造只剥对应后键 + 场景派生同步 fluids 五坑（PITS 405，
  门 213 v3.23.0 V3-10a 末地维度框架）**——① **场景手术选位 = 先探
  地形**：fresh 世界出生点邻域是丘陵（feet 54 起爬升）——body 层环 +
  地板手术被高处地形埋没（黑屏 + RMB 全落空，假象极似「没瞄准」）；
  纪律 = **7×7 挖深坑**（目标层..70 air + 目标层−1 石地板）平顶化，
  与绝对高度无关（门内首探 → 二探实证）。② **shader 无光分支只读
  u_caveAmbient**：basic.frag `light <= 0.001 → amb = u_caveAmbient`
  ——无光源维度（10a 末地全岛 light 0）的 ambient floor 须 **u_ambient
  + u_caveAmbient 双 uniform 同设**，单设 u_ambient = 岛面仍走
  config 0.03 cave floor = 全黑截图（门内黑屏首因之二）。③ **GCC-16
  -O3 maybe-uninitialized 假阳性族**：新代码增量改变 -O3 内联决策，
  **既有** serializeSlotEntry 的 Json variant 假阳性复发（`-Wall
  -Wextra -Wpedantic -Werror` 下报错但行为正确）；`noinline` 属性
  无效，**结构隔离有效**（大段序列化抽独立静态函数 + 测试 TU 的 cell
  构造抽助手）；判别纪律 = 先验 HEAD 树同编译器干净（真回归 vs 假阳
  性），再动结构。④ **存档伪造真形 = 只剥对应后键**：format-30 伪造
  若用 pre-30 strip 助手（剥 nether/dimension = 30 必携键）= 缺键假
  失败；正确 = 只剥 31/32 键（creative/end/end_entities）保留 30 键；
  pre-32 strip 助手（5 文件本地副本）须随 format bump 扩新键。⑤ **场
  景派生须同步 fluids**：从带 fluids 编辑的 base 派生新场景清 blocks
  不清 fluids → init rc 1「cell occupied」（fluid 落生成固体格）——
  派生时 blocks/fluids/fires 三节同清。
- **git checkout 还原回退未提交功能 + 骑乘场景视线三件 + demo 瞄准
  换算 + Space 双击窗 + 分离 opt-out 五坑（PITS 404，门 212
  v3.22.0 V3-14d strider 骑乘）**——① **`git checkout --` 还原
  temp 改的数据文件 = 未提交的功能加法一并回退**：S6 点名臂
  （temp 改坏 → 跑 → `git checkout --` 还原）把**同文件里未提交的
  功能键**也回退了（v3.21 piglin.json 的 barter、v3.22 strider.json
  的 rideable 两连踩）——后续探跑静默用旧数据（谓词假 = 瞄准全对
  也不触发，假象极似「没打中」）。纪律 = temp 改动用 python 原地
  改 + **手工字符串还原**（非 git）+ 还原后 **grep 回验功能字段
  仍在**。② **骑乘场景视线三件 = 贯通沟 + 桥 + 灯**：1×1/浅沟的
  rim 遮挡（射线降过台面 y 在沟口外 0.09-1.1m）→ 贯通沟（目标列 +
  进深列全挖到流体顶，射线沿线每列空气）+ **桥格**（流体顶 +1 的
  固体顶面 = 玩家起点/骑行通道，免 burn 且同层可行走）+ **灯排**
  （glowstone 高位照亮——18 格上 = 光 0 不可见，6 格上 = 光 9；
  **灯位须对 spawn 光门验算**：strider 15 门，脚格光 ≤15 不变）。
  ③ **demo 瞄准换算**：pitch/yaw 按**体心**（feet + height/2）非
  feet（feet 距 5.54 > kReach 5.0 但体心 5.0 恰界 = MISS 假象的
  反面）；delta px = Δrad / mouseSensitivity **0.0025**（180° =
  1257px 单帧——mouseDelta 无钳制）；LMB 捕获点击**先打空**（下方
  桥面/流体，勿打坐骑 = 1 HP + 击退污染）。④ **Space 落乘须绕过
  双击飞行窗记录**：落乘 tap 若记 m_lastSpacePressTime = 落乘后速
  按误开飞行——落乘分支在记录之前 return。⑤ **分离 pass 顶坐骑**：
  骑手盒（背位起 1.8）与坐骑盒（1.5）设计性重叠 → separateEntity-
  List 逐帧把坐骑从骑手脚下推出；`collidesWithEntities()` 虚门
  （弹道 opt-out 先例）首消费于 mob = `!m_ridden`。
- **demo 观察红线 + run 目录 stale 资产 + kReach 瞄准 + 生成环
  视线 + ambient 耗流五坑（PITS 403，门 211 v3.21.0 V3-14c piglin
  交易）**——① **demo 引用存档槽 = 永不回写**（game_init
  saveSlot.reset 观察红线）：CLI「drop --save or match it」的
  match = 红线不写而非写档——交易臂终态权威 = 终帧截图 ×2 RAW +
  DEBUG 动作行（`bartered with 'piglin' (...)` 逐字恒等 = 帧锁定
  roll 实证），勿等「World saved」。② **run 目录 stale assets**：
  池变体/副本树每次仓内资产改动后必须**整体重拷**（rm -rf + cp -r
  + 重打池补丁）——两连探跑静默用旧 piglin.json（targetMob HIT +
  无 barter + gold 未动 = 数据缺而非瞄准错，假象极似「没打中」）；
  判别 = 拷后 grep 目标数据字段存在性。③ **kReach 边界瞄准**：
  眼-mob feet 距 5.54 > kReach 5.0 但眼-体心 5.0 恰界内——瞄准
  验算按**体心**（feet + height/2）非 feet；校准工具 = 临时插桩
  HIT/MISS + 近 mob 位打印（PITS 383③ 定界后移除重建纪律，门内
  实证 3 轮：MISS(aim 偏 0.47x) → HIT 无 barter(stale 资产) →
  HIT + barter(数据齐)）。④ **生成环视线几何**：scan 序 = dz 降
  dx 升（ring ceil(maxRadius) 圈）——钉目标 cell 须拒**全部
  scan-序先行格**（本门 12 拒生沟：dz=-6 行 1 + dz=-5 行 7 +
  dz=-4 行 4 = 先行有效格全灭，目标 (dx=0,dz=-4) 首中）；1×1
  洞**不可见**（2 深挖洞的 rim 遮挡：射线降过台地顶 y53 的 z 点
  = 洞口远端外 0.09-1.1m）→ **1×3 视线沟**（超环 cell【dist 3 <
  min 4】自由挖，不扰生成）。⑤ **ambient 每帧耗流**：ground
  ambient 每帧 roll uniform01（流态 = 点击帧的函数）——xdotool
  ±帧抖动破 roll 恒等（两次 run 掷出不同物 = savenorm 必裂）；
  **断言 roll 结果的输入臂必用 authored demo**（帧锁定，roll 逐字
  恒等），xdotool 只用于结果不变量型断言（「某物入包」级）。
- **下界决定性场景 + 字体码点笔误 + canary --frames 五坑（PITS 402，
  门 210 v3.20.0 V3-14b ghast）**——① **下界生成决定性构造三件**：
  **环清三带**（kSpawnFloorDelta 2 → 地面 pick 的 floor top 须 ∈
  [player±2]；只清一层沟底 top 仍在带内 = 地面 mob 饱和 cap 吞 ghast
  抽选【scene v1 实证：4 只地面 mob 后 cap reached】；清 y50-52 三
  带 = 沟底 top 50 出带 = 地面 pick 全败 cap 永不饱和）+ **obsidian
  顶盖**（in-air 生成 = 柱内顶向下扫描首个 airCells 全空气格；无
  顶盖 ghast 生 y121 天花板下【scene v2】，顶盖 y58 起 feet 56 =
  kDetectVertical 2.0 眼差 3.0 不可见不发射【scene v3】，y57 起 feet
  55 = 恰线 dy 2.0 可见 = 定案）+ **场景手术必需字段**（player.
  effects format 8+ / absorption format 12+，pop 掉 = init 点名拒载
  ——两次踩坑）。② **mob 不入档 = 「同位重生」假说陷阱**：format 30
  nether_entities 只存 items（设计项，deviation 6）——两次「同 cell
  ghast spawn」= 新抽选落同确定性 cell（前一只漂移出 kSpawnClearance
  1.0），非重生；**死亡反证法** = 死 mob 必留 XP orb（xp>0 恒发，
  120s 寿命）+ 掉落（0-1 roll 可 0）——终档 orb 缺席 = 未死。③
  **爆点 = 火球盒底位**（arrow->position()，非发射眼非盒中心）：正/
  负对照格的判定距离按盒底算（玩家接触爆点在玩家盒边 → 头顶 1.2-3.0
  的 netherrack 架被破、br 3 obsidian 平台/顶盖恰界存活；顶盖卡壳
  爆点在盒底 → 距发射 ghast 中心 1.91 = 5 自伤【MC 免疫自身火球 =
  记档偏离】）。④ **字体一致性 pin 抓不到码点语义错**：V3-14a 加的
  「第二爆炸字」= 爽 U+723D（本意 炸 U+70B8）——charset/表/PNG/
  单测四处一致地错（430 排序连续 + FNV 全自洽），首渲染（死因屏
  crop）才显「爆?杀死」。**加 CJK 字形必目检新字 glyph + 首渲染
  E2E crop**（生成器 emit snippet 后 grep 目标字 U+XXXX 回验码点）。
  修复面 = charset 换入 + 九 glyph 重格 +1（0x70B9..0x7206）+ top-
  512 红线 131072 px 恒等 + **S1 锚字节恒等**（锚场景无消费方文本 =
  免重锚）。⑤ **canary headless 必 --frames > demo total**：--demo
  无 --frames = 播完进 finished panel 观察循环等观众 ESC/Q，
  headless 永等（10 分钟无输出假 hang）；timeout 杀进程留的 mid-run
  autosave 双跑「EXACT」= 假阳性证据陷阱（同模拟时刻 auto-save 恒
  等 ≠ 终态）——demo total = Σdts×60 帧（example 266 / dig 561 /
  build 571 / fly 541），--frames 700 通吃。
- **爆炸门场景三纪律（PITS 401，门 209 v3.19.0 V3-14a 爆炸机制）**
  ——① **森林生物群系 = 到处可燃**：blast 必点火 → real-dt 火寿命域
  （PITS 385：RAW 不适用，savenorm 权威）——**密封石室场景**（房间
  全 stone 编辑填充 blast 全域 + 玩家空气口袋 + 场景手术去火
  【PITS 398①：移除 fire 日志条目，漏移 = init 点名"fire block has
  no fires entry"】）= 无火确定性域。② **blast 破回生成态 = 日志条
  目消失**（blocks journal = 与生成世界的 DIFF，非事件日志）：断言
  破块用 `blocks.get(cell) == None` + **界外对照格**（恰好 radius 处
  local 强度 0 = 存活 pin，(3,56,0) 先例）+ 房内石墙残留对照，勿断
  "air 编辑存在"。③ **地下生成火簇回落**：场景去火后载档世界生成
  重放 3 团火（(23,35,28) 簇 + 1 蔓延）= 存档 fires[] 恒 4 条
  real-dt——断言域 = savenorm（剥 fires[*].remaining）+ 截图 RAW
  （火在 y35 地下不可见）。
- **demo 输入四坑 + X grab 屏捕 + 门机窗口口径（PITS 400，门 208
  v3.18.0 V3-11b 创造物品栏）**——① **demo 无初始指针锁定**：游戏
  启动指针未锁（首次 LMB = 捕获帧，game_interaction 的 capture 路径），
  一切 locked-pointer 门控键（G/E/C/挖掘）在 demo 里必须先有一击
  捕获 LMB 才生效——门 207 的 S2 "G 切换"因此从未在 demo 里生效
  （其"即挖"实为 f21 捕获次帧，"结果存档"实为场景副本，F5 被
  save-spec 红线禁用 = 见②，记录已修正，补证 = 门 208 S2c）。②
  **demo save-spec = 观察红线禁 F5**：replay 的 world = save slot 时
  `m_args.saveSlot.reset()`（该槽永不回写）→ F5 handler 同判空报
  "no save slot"（WARN 不显 = 默认 info 级漏看，PITS 392 族）；
  **结果捕获只存在于 fresh spec + --save**（退出写 = 回放结果的唯一
  落盘点）。③ **xdotool 数字键双投递**：`xdotool key 2` = KEYDOWN
  （热栏选择）+ TEXT_INPUT（'2' 字符）——搜索聚焦态下数字入搜索串
  （"app2" 无匹配 = 授予全灭假象）；定案 = 物品栏 tab 开时数字 =
  文本不切热栏（MC 搜索焦点语义），槽位须在开面板前选。④ **X
  指针抓握阻塞外来 X 客户端**：游戏捕获指针期间 `import -window`
  等屏捕恒挂 EAGAIN（X grab 纪律）——面板态视觉证据 = **游戏自身
  退出截图**（退出时面板仍开 = 帧定格捕获）；屏捕只许在指针自由
  窗口。⑤ **门机实际窗口 = 679×744**（config 请求 1280×720 被 WM
  约束不生效）——布局探针/点击坐标必须按**截图实测尺寸**算 UI
  空间（÷ui.scale），且臂必须 `--config` committed 口径（用户
  ui.scale 2.0 = PITS 394 族，漏 --config 坐标全错）。
- **format bump 测试面 4 类降级点 + demo save-spec 结果捕获（PITS 399，
  门 207 v3.17.0 V3-11a 创造基础）**——① **存档 format 跳变 = 测试
  面全家**（首跑全套 61 失败全此族，非实现 bug）：4 类降级点须同
  commit 盘点——(a) **strip 助手本地复制 ×5 文件**（test_save/bed/
  campfire/drown/enchant_save 各持一份 `stripFormat30Keys` = 升
  `stripFormat31Keys` + 新键 strip）；(b) **手动 withoutKey 链**
  （SaveFormat8Test 的 player rebuild 链加 creative 一环）；(c)
  **inline rebuild**（test_durability player30 块 `k != "dimension"`
  加 `&& k != "creative"`）；(d) **gzip identity 测试**（29→30 rebase
  29→31：模拟旧档 strip creative + format 断言 + 往返断言）。盘点
  口诀 = grep tests/ 的 strip 助手 / `"format\": 30` 断言 /
  `asInt(), 30` 断言 / withoutKey player 链。② **demo save-spec 回放的结果捕获**：world = save slot spec 时
  `--save` 须匹配槽（rc 2 点名）且退出**永不回写槽**（观察红线）——
  门 208 实证红线同时禁用了 F5（saveSlot.reset = F5 判空 WARN，
  门 207 的"F5 结果捕获"记录无效 = PITS 400①②）；**结果捕获 =
  fresh world spec + `--save` 的退出写**（唯一落盘点）。fresh world
  spec（4 canary）无此问题（常规退出写档）。
- **场景手术三坑 + 动画内容的门协议（PITS 398，门 206 v3.16.0
  V3-15 小批）**——① **新种子 123456789 的 fresh 档自带 3 团地下火**
  （(23,35,28)/(24,35,28)/(26,35,27) y35 视角外，worldgen 产物，全
  config 同现）：场景存档继承火 = fire 家族 real-dt（PITS 385）破 ×2
  RAW 域（fires 3↔4 蔓延漂移实证）——**场景手术先去火**：移除
  `blocks` 里的 fire 条目（单元格回落生成值）+ `fires: []`；**勿加
  air 覆盖**（同格双日志 = "duplicate block edits" 拒载）。② **存档
  手术格式**：流体日志 = `[x,y,z,level,name]`（**level 在 name 前**，
  熔岩满级 = 7）进 `fluids` 数组——块数组写流体名 = 静默错位；
  `player.armor` = **命名 dict**（head/chest/legs/feet）非数组
  （写索引键 = "not a known slot" 拒载）；池区地形表面 = 53（种子
  实况）——流体格落 solid = "cell occupied" 拒载（PITS 390 续），须
  先挖 air 再填流体 + 石环保险。③ **动画内容的门协议**：退出渲染帧
  数 off-by-one 抖动（PITS 391② 族）× 高频纹理（portal 漩涡）= 截图
  ×2 RAW 差 ~1300 px 全在动画 tile 区（相位差 1/120 tile）——**动画
  内容（UV 滚动/粒子）截图 ×2 恒等不是有效断言**；权威三件套 = 存档
  ×2 RAW（模拟确定性）+ **动画关控制臂 ×2 RAW**（管线确定性，
  `portal.anim/steam: false` 同场景复跑恒等实证）+ 单跑动画目检 /
  双帧 diff > 0（f400 vs f460 = 3560 px）。另：`MC_LOG_*` 宏 = 单参
  消息串（无 printf 格式）——插桩日志用 `+ std::to_string()` 拼接。
- **fScale 不含 ui.scale + 字体加字工作流（PITS 397，门 205 v3.15.0
  死亡统计屏）**——① **`fScale(s) = s × m_fontScale`（仅 ui.font_scale，
  不含 ui.scale）**：makeTextVertices 的字形物理尺寸 = 16px × ui.scale
  × fScale 参数，但**行距/坐标是调用方给的物理 px**——按「fScale(1.0)
  = 一行物理高度」算布局 = 低估 1 个 ui.scale 倍（死亡屏 8 行首版全叠
  在一行，门内 ×2 RAW 恒等 + 裁剪目检捕获）；文本行布局用**固定物理
  偏移**（demo 面板先例 h/2±N，行距 ≥ 26px 覆盖 ui.scale 2 的 32px
  字形 cap 高）。② **加 CJK 字工作流**：字形表查缺（418→428 字表在
  `tools/generate_font.py` CJK_CHARSET，代码点排序）→ charset +1 +
  CHARSET_COUNT +1 → 重跑生成器（TTF pin + legacy 33 位级自检 +
  top-512 红线 + 扩展区**重排格**：新字之后全部 +1 格）→ snippet 手贴
  `src/ui/font.hpp` kCjkGlyphs（tools 永不碰 src/）→ **test_font 4 锚
  重钉**（PngBytes FNV / TablePinned 尺寸+成员格 / ExtendedCellsPinned
  全向量 / UvCellPositions）——ExtendedCellsPinned 的 vector **末元素
  无尾逗号**（`{0x732A, 384}};`）= 正则重钉必漏，单独查。③ 扩展区重
  排格**零像素面**论证 = 无输入渲染无 CJK 文本（教程 = locked pointer
  才显）→ S1 锚恒等（门 205 实证）。
- **demo sim 镜像常量漏 bump + GameKey 尾钉 kKeyCount（PITS 396，
  门 204 v3.14.0 V3-8b 手柄映射）**——① **`tools/make_example_demo.py`
  的 `SIM_VERSION` = kDemoSimVersion 的 Python 镜像**：C++ bump
  （1→2）后忘记同步 Python 常量 → 重新 author 的 example.dmo 静默
  写成 sim 1（recorded_with 却是新版 = 自相矛盾的资产）——门 S2 首跑
  即被 sim 门点名拒收**捕获**（正是 sim 门的设计目的 = 金丝雀先于
  用户发现）；教训 = **bump kDemoSimVersion 时 grep 全仓镜像**（C++
  常量 + Python 工具 + 文档计数）。② **`kKeyCount = GameKey::T + 1`
  = 尾成员钉**：GameKey 加成员（FlyToggle）须同步 kKeyCount——漏更
  新 = 新键索引越出 `std::array<..., kKeyCount>` 边界（-Werror 零
  报警，静默 OOB）；enum 尾部「Keep in sync with kKeyCount」注释是
  唯一守卫，加成员先 grep kKeyCount。
- **S1 锚假失败 = 用户 config 调值 + 时钟映射误读（PITS 394，门 203
  v3.13.0 demo sim 版本）**——base19 锚 = **committed config** 捕获
  （ui.scale 1.5）；用户其后把工作树 config.json 调成 ui.scale 2.0
  （规则：永不提交/还原）→ 无输入截图时钟/XP 文本 4/3× 放大 + 位移 →
  S1 ≠ 锚**假失败**（差 3846 px 全在 UI 文本带：右上时钟 + 底部 XP
  「0」两带，世界/HUD 图标零 diff）。判别三件套：① 像素 diff 仅 UI
  文本带 ② glyph 尺寸比 = ui.scale 比精确（152/114 = 2.0/1.5）③
  `git show HEAD:config/config.json` vs 工作树 diff = 恰 ui.scale 单键
  → **S1 锚比较失败先 diff config**（committed vs 工作树），有 UI 几何
  调值 = 用 committed config 副本 + `--config` 重跑 S1（锚语义 =
  committed config 态）。伴生误读教训：`clockString` = dawn 对齐映射
  （hour24 = (t−kDawnStart 0.05)×24+6）——start_time 0.25 的表读
  **10:48 非直觉的 6:00**（day-plateau 天空 ≠ 正午表读；noon = t
  0.30），时间断言先套公式推（`day_cycle.hpp` 默认注释「// noon」已
  随本版更正）。
- **demo 编写（--demo-author）几何三坑（PITS 393，11-06 预设教程
  demo）**——① **初始俯仰 = −0.25 rad 非 0**（spawn 默认 pitch）：
  瞄准像素换算从 0 推 = 放置/挖掘全偏（实证：dy 158 以为 −0.395 实为
  −0.645，4 个放置点 3 个偏 1 格 + 1 个侧脸命中）；校准 = **单点微
  demo 实证**（锁指针 + 单发 mouse_move + RMB 放置 → 读存档实际落
  块，反推有效像素窗——环 1 格地面放置窗 dy ∈ [330,508]@sens 0.0025
  不含偏移 / 含偏移 [145,315]）。② **按住 Space = 第三次 tap**：
  双击窗 0.3 s（18 帧）内的任何 space key_down 都参与 flyToggle
  判定——双击起飞后 <18 帧内再按（升空 hold）= 立刻切回飞行关
  （实证：f130/f142 起飞 + f155 hold = 13 帧飞行后走路；修法 = hold
  起始 ≥ 第二 tap + 20 帧）。③ **demo 版本指纹 = TM_VERSION**：
  升版后旧 .dmo 拒播（「recorded with … incompatible」点名，设计
  纪律）——**提交仓的 .dmo 须随版重新 author**（--demo-author 逐字节
  可复现 = md5 恒等实证，时间线 JSON 即人类可读源）。另：探针算
  角度的 double-normalize bug（归一化后向量再除 len = 角度系统性
  偏浅）——**角度输出前核一遍归一化**，或直接用 raycast 命中格
  反推（probe4 范式：扫 dy 窗报命中，不手算）。
- **门日志 grep 假阴性（PITS 392，门 202 阴影缩尺报障）**——
  `mob spawn f...` / 多数子系统事件行 = **MC_LOG_DEBUG**：info 级
  门跑里 grep 事件计数恒 0 ≠ 事件未发生（首跑 "0 spawns" 误判，
  crop 目检实证 3 只羊在场）——事件计数断言的门跑加
  `--log-level debug`，或截图 crop 目检互补（日志计数与像素证据
  二选一须在场，勿以 info 级零计数当"未发生"证据）。
- **demo 门脚本六坑（PITS 391，门 201 V3-9 demo 回放）**——①
  **UI 批绘制序**：renderUi 的 addText/addQuad 经 batchFor 追加进
  `batches`，但主批冲刷循环在调用点之前已遍历完毕 = 顶点永不被
  drawUiBatch 消费（demo 角标/面板/暗帷全不可见；冒烟"面板像素"
  声称与门 E2E 矛盾 = claims 非 evidence 纪律实证）——修复 =
  自包含独立批（局部 vector 块内自冲刷）或移到冲刷循环之前。
  ② **截图 = swap 后读 back buffer = 落后一次渲染帧**（既有全部门
  语义，跑间恒等从未暴露）——headless 放完态退出（--frames 超 demo
  长度）的退出帧内容（帷/面板）需 still 帧**双渲染**才可被截图
  捕获（交互运行零影响；中段截图 = 第 N-1 帧内容）。③ **录制带
  --save = 闭环起点漂移**：槽会话 demo world spec = save 引用，而
  槽在录制退出时被终态覆写——录制→回放闭环须 **fresh 会话**（无
  --save，spec = fresh seed）。④ **author 输出名 = 输入基名 +
  .dmo**（timeline.json → timeline.dmo，非 --demo-record 的
  显式/时间戳名）。⑤ **g139 插桩标记锚 gameplay 循环**：V3-9 把
  run() 拆 runGameplayLoop + runDemoReplay，回放循环无标记 = demo
  自成本 PERF-WIN 零输出——perf 树手工镜像 3 测量点（scratch 不入
  库，PITS 387 族延伸；改循环结构前先 grep g139 锚）。⑥ **暂停态
  + --frames = 设计不退出**：headless 退出仅 `m_demoFrame ≥ total`
  触发——门脚本暂停探针（ESC 后不再恢复）会挂到 timeout；暂停帷
  像素证据 = 结束面板共路径覆盖（m_demoPaused 与 endPanel 共用
  demoQuad/demoText 块）。
- **场景手术几何三坑（PITS 390，门 199 V3-5 建筑内容）**——①
  **场景室坐标须查参考地形**：demo 区表面 y=53（seed 123456789
  发行值）——首跑水室放 y=50/51 = 参考石内，流体编辑 load 拒
  （save.cpp "cannot apply save fluid edit ... (cell occupied or
  level unchanged)"，窗口即毁 = 输入臂 BadWindow 假象）——场景室放
  y≥55 参考 air 区（块编辑覆盖任何参考均可；**流体编辑拒 solid
  参考**）。② **开放水源必漫溢**：源水（level 8）每 tick 扩同层邻
  air——无围堰"池"32 格 → 300f 后 402 格流体编辑（×2 恒等但断言
  计数全错 + 视觉淹没场景）——密封池 = 满底 + 顶周围墙环
  （24+24 格实证 32 恒定 60f+）。③ **发货世界自带确定性 fluid-
  settle 编辑**：程序湖边缘非源水（level 6-7）在 base 30f 跑中结算
  入档（seed 123456789 实证 x25-30, y34, z27-28 共 9 格，距 spawn
  ~30 块）——场景终档断言须**自格 scoped**（池格坐标精确匹配），非
  水格全量计数。
- **门脚本生成臂五坑（PITS 389，门 198 V3-3 下界 mob）**——① **门
  QUIET 配置 mobs.enabled = false 是静默纪律**：锚/无输入基线跑用
  g179_quiet.json（mob 生成全禁 = 基线干净），**生成臂须 mobs-on 变
  体配置**（g198_mobs.json = quiet + mobs.enabled true）——首跑零
  spawn 且无尝试日志 = 查配置先于查代码（插桩实证 enabled=0）。②
  **sed 派生门脚本的 OUT 目录要换**：g198_s1 首跑 OUT 仍指 s197/
  = PNG 落别处，`cmp -s 缺失文件` 静默假 DIFF（"S1 ANCHOR DIFF" =
  文件不存在）——cmp 前先 `ls` 验文件。③ **spawn 行坐标正则须含负
  号**：`at (x, y, z)` 的 z/x 可负（`[0-9.-]*`），`[0-9.]*` 漏全部
  负坐标行 = "NO SPAWNS" 假红（实际 4 只已生成）；另 "Registered
  mob" init 行 ≠ spawn 行（池隔离断言须锚 "mob spawn f"）。④
  **maxMobs cap 吞后续尝试**：4 只存活后每次尝试 "cap reached"（mob
  不跑 40 块不 despawn）——低权重 mob（strider 1/31）只在首批 ~4
  次抽选中有机会（8×600f 零命中 = 0.31 幂次运气内）；**决定性
  构造 = 环全清**（4704 air 编辑清掉生成环台地，留玩家立柱）→
  陆地 pick 全 "no valid cell" → cap 永不饱和 → 每次尝试新抽
  （1200f 场景 P≈71%，3 场景 99.9%）。⑤ **传送落点 = 生成压制
  位**：portal 光 11 场 + 下界原点 12 保护圈（hostile）= 落点周边
  环全拒（尝试全 "no valid cell"，机制正确非 bug）——下界生成臂用
  远离落点的高原场景（(13.5, 53, 0.5) 级）。air 编辑合法
  （落盘档 blocks 段 'air' 名 = 显式清空，实证 63-4704 格保留）。
- **输入门脚本四坑（PITS 388，门 197 Part 2 下界深化）**——①
  **timeout 包装使 `$!` = timeout 的 pid ≠ 游戏 pid**：`xdotool
  search --pid` 按 _NET_WM_PID 匹配 = 全败（FOCUS-FAIL / 窗搜空）——
  输入臂的游戏**直跑**（`--frames` 自限，无需 timeout 守护），
  `tp=$!` 才是游戏 pid。② **短 hold 的按键注册抖动**：1.0 s W-hold
  的灵魂沙步行比值实测 0.823（非 0.4）——排查终档坐标/平台几何全对
  后 = 输入时序伪影（XTEST keydown 相对窗口就绪的注册延迟 ±0.5 s
  量级）；3.0 s hold 稀释后比值 0.403 = 物理真值（单测 0.4±0.005
  同款）。**比值类输入断言 hold ≥3 s**（抖动/hold ≤ ~15%）。③ **水
  放置守卫拒玩家重叠格**：yaw 0 射线 x 恒等 = 命中格 x 恒 = 玩家格
  x → 顶面落位 = 玩家自身 feet 格 = 放置被拒（桶保留假"无反应"）——
  aim 几何须落**非玩家格**（双行平台 + pitch −1.0 让落位在前方第二
  行，验算 z = 0.5 − 1.62/tan(pitch) 落格 + 玩家 AABB 不重叠）。
  下界蒸发臂无此坑（T1 谓词在目标解析前 = aim 无关）。④ **性能 A/B
  不得与流送/输入负载臂并行**：同机并行 1800f 下界流送跑使 300f 窗
  upd med 0.444→0.806（+80%）——changesApplied/savenorm 不受影响但
  时序窗失真，独占复跑才入档。
