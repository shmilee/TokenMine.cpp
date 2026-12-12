# v3.53.0 demo 变卡修复批（门 252，12-11/12）

> 12-11 用户实机报障「demo 运行一段时间帧率变慢；宫殿升空查看时可见范围
> 变大帧率一下掉很多；其他 demo 也会」的完整修复批。四层根因（流送全盘填 /
> 传送帧幻影盘 / 世界生成海下雕洞 / 薄膜 worker 积压）全部门内判决，
> **sim 2→3**（worldgen = sim 面）+ banner 3.53.0 + 14 dmo 重盖。
> 宫殿全片 107–150 s（越界后永久 9–10 帧）→ **19.4 s（397 sim-fps 均值）**；
> 六支 pin demo pace 全名义。PITS 490 四层 + 判决链 + 5 否决史。

##  demo 变卡修复批 v3.53.0（门 252，12-11/12 用户实机报障：流送悬崖 + 幻影盘 + 海下洞穴管线 + 薄膜 worker 积压，四层全修）

### 用户诉求（12-11 实机）

> 有些 demo 运行一段时间，窗口的帧率会变慢，与程序预期的时间速度不一致。
> 1. 宫殿建好后，升空查看时，当世界的可见范围变大了，帧率是一下掉很多的，人眼可见的变卡。
> 2. 其他 demo 运行到一定时间，也会这样。

### 复现（帧锚定截图 mtime 曲线，非标题 FPS——demo 期 m_fpsSmoothed 读录制 dts 恒 60 = 假象）

`--screenshot-every 300` 的文件名（模拟帧）× mtime（墙钟）差分 = 真实 sim-fps：

- **宫殿（6×）**：f0–f6300 = 350–390 sim-fps（达标 360）→ f6450 = 87 →
  f6600+ = **9–10（36× 变慢）** 直到结束。变慢起点与 `Chunk streaming
  engaged (radius 80 columns)` 日志行逐毫秒重合（升空 W 腿 f6426 过 x16 =
  初始盘东缘）。
- **十支批量普查（实机，用户 config vd80/ui2.0）**：

| demo | speed | engage 帧 | 触发 | 爬速 |
|---|---|---|---|---|
| palace | 6× | f~6426 | fly-out 过 demo 区东缘（x16 = 列 1） | 9–10 |
| materials | 6× | f~7283 | 东行标本床过 x16 | 11–12 |
| river | 6× | f~1350 | 挖 x17（列 1 缘） | ~10 |
| night | 6× | f~370 | kite 腿过 x32（列 2 = journal 盘外缘） | 待补 |
| nether | 1× | f~715 | 穿越后首个 W 走腿出 3×3 catch-up 缘 | 待补 |
| dragon | 1× | 入口帧 + 珍珠落点帧 | 见根因②（幻影盘 + End 盘薄） | ~9 |
| mining/food/regen/house | 1× | 无 | 全 tour 在初始盘内 | 59–60 零漂移 |

「其他 demo 也会」= 这六支，非普遍（四支小 tour 的 1× demo 满速 30 分钟无漂移实证）。

### 根因（三层，逐层门内定案）

① **流送全盘填（pacing 层）**：scene 形初始盘 = 4×4 demo 区（列 x,z ∈
−2..1，buildScene 先 fresh 生成后 tryLoadSave 覆写编辑，盘不替换）+ 场景
journal 列；`kStreamTriggerDistance` 1 = 玩家列正交邻格缺列即 engage；
engage 后填**用户 config view_distance（80，cap 64）的全盘 = 12853 列**
（gen ~1.6ms/列 + mesh ≤6 + light ~8.4ms/box，4 worker，per-update flush
下限 ~10ms）→ 6× 预算 100ms/6 帧击穿；pacing 墙钟锚**无追帧**（既有
文档偏离：慢帧只漂移不补偿）= demo 实时被拖长 30×+。

② **传送帧 stale-ctx = 错空间幻影盘（引擎真 bug）**：`update()` 头部捕获的
`activeCtx` 在传送帧已过期——`travelEnd`/`travelPortal` 在 update 中段翻
`m_playerDimension` + 换坐标空间，而 streamChunks/postMeshJobs/
postLightJobs/postFluidLightJobs 仍用旧 ctx = **源维度拿目标维度坐标做
流送决策**。TEMP 插桩定案（dragon End 入口帧）：`player col (2,0) dim=ow
loaded=16 n(S,N,E,W)=MMML`——End 落点 (40.5,0.5) 按主世界读 = 块 (32..47,
0..15) 在 demo 区外 → 主世界幻影 engage 填 (2,0)±64 全盘（玩家永不见，
纯废工 + 驻留 128 列）。修 = 流送族四调用改**传送后重解析的 `streamCtx`**
（头部捕获保留给 unloadFarColumns = 该帧传送前位置+维度的自洽对）。
零 format/sim 面（journal 不变 = 幻影列纯生成无编辑；canary 4 无传送位级冷）。

③ **海下洞穴管线 = 稳态爬行的真根（世界生成 artifact：海床下雕洞）**：pin（①
修）把 fill 限到 197 列后稳态仍 87 ms/update（TEMP-PERF2 分解：全在 update
头部 flush，fluid tick 本体 3.2 ms）= worker 池双层饱和（churn 列 → fluid
light 队列 + 每 tick re-mesh 恒在飞）。**机制三层定案（TEMP-OSC 逐 tick +
TEMP-TRACE 五列逐拍 + TEMP-BAKE 流体前原烘焙剖面）**：a) 原烘焙（seed
123456789 实剖面）= 海平面 **y34** 的 w8 海柱 + **水下列（h < seaLevel）
里被雕出的洞穴**——开敞竖井（(10,58)/(11,59)：海水直接坐在洞空气 y17-29
上）/ 密封洞柱（(10,59)/(10,60)：草塞 y30 + 洞 y17-29）/ 薄洞片
（(9,59)：y29-30）；b) 环 = 海 w8 沿开敞竖井级联下洞（1 格/tick 传送带）
→ 洞网 → 薄片池 w7 **每 tick 侧渗 w6** 进密封洞柱缺口 → w6 逐格下落至
洞底 y17 → 底格被吸收（L=6 < 池 B=7，**孤立**——flip 相位中底格上方恒
air，任何「上方有水=支撑」判定恒不触发）→ 管线永续；散落带（偶/奇 y 的
w6 交替）= **管线在途态**（6 格在途 × 12 格行程），全盘普查 1159 列 /
6830 水格 / 稳态 257 格/tick；c) 早期「worldgen 烘焙散落水柱」读法 = 误
（TEMP-BAKE 实证烘焙是实心洞+实心海柱，散落带纯是流体动力学产物）。**四
方案全否决（门内实证）**：v1 整列抽干（海级联回填，振荡重现于新水态——
吸引子 = 几何+供能，非水态）/ v2 通风口塞（双门生效 flush 92→10 ms，但
流体 tick 本体 + 谓词扫描在 6× 预算下仍 25% 慢）/ v3 口部墙（墙集必须 =
全供水路径：全水柱墙后 57 格残留在新位点，全盘普查证系统跨全 197 列 =
6830 格 mega-wall 不可行且纯内容 hack 不修活世界）/ 流体规则 L<B 支撑修
（对 flip 恒不触发 + 去吸收引入悬崖薄膜栈无界生长风险【FLUID-1 立吸收的
理据】——已回退）。**定案修 = `caveCarvesCell` 水下列早退**
（`height < seaLevel → false`，spawn-clear 同形逐列谓词）：水下列烘焙 =
实心地形 + 海上 w8 = 平衡态（静态），海下洞穴系统不存在 = 管线失去几何，
churn 257 → **31 格/tick**（残余 = 海平面带 y30-36 的海岸薄膜类，
KNOWN_ISSUES 早已接受的「站流水瀑布」非缺陷面，视图外 ×2 RAW 确定，
99.11 worker 追赶流水线有界成本）；干列（h ≥ seaLevel）位级 legacy（guard
不触发）。**活世界受益 = 用户报障的实形**（其海岸探索的 vd80 全盘跑同一
管线，demo 只是首个实例）。

### 实现

- **修 1/3 = dmo world-spec `view_distance` pin**（scene 形第 6 可选键）：
  strict int 4..64（设置页 stepper 同域 + kStreamCapRadius 上限），absent =
  位级（旧 dmo 全冷），present = **buildScene 前** m_config 单源覆写（seed
  采纳 applyDemoArgs 同站——streamRadius 一次性读 + nether/end 双子 + fog
  fill clamp 同源全跟随）。**绝对值覆写 = 「demo 确定性永不骑用户
  config」**（mobs pin 纪律）：任意用户 config 下 demo 同节奏同世界态。
  六支钉 **8**（disk(8)=197 列，fill ≈180 列 ≈ 6× 下 ~8 s，fog rim 128
  块 = 内容最远 ~60 块全清晰 + 远景雾收；宫殿终位 (34.5,76,15.8) 列 (2,1)
  到宫角列 (−1,−2) 距离 4.2 < R+1=9 = **宫殿永不被卸载**（unload
  hysteresis R+1）；nether fog 96 / end fog 48 < 128 = pin 对两维雾零触，
  只 cap 流送）。pin 单独不够（门内实证：fill 完成后稳态仍爬——③ 的成本）。
- **修 2/3 = 传送帧 streamCtx 重解析**（game_frame.cpp update()：流送族
  四调用用传送后维度，unloadFarColumns 保留传送前捕获）。
- **修 3/3 = 水下列不雕洞（世界生成 guard，定案）**：`caveCarvesCell`
  逐列早退（`height < seaLevel → false`，GEN-1 spawn-clear 同形）。sim 面
  （worldgen = 世界烘焙 = 帧锁定语义）→ **sim bump 协议全量执行**：
  kDemoSimVersion 2→3 + banner 3.53.0 + 18 dmo 重盖 sim=3（含 4 支
  timeline 侧车；example.dmo legacy 非 sort 形 = 1-B 字节手术）+
  `tools/demo_worldspec_patch.py` 扩 `sim=` 面（no-op parity 自检孪生）。
  **测试重钉族**（世界生成演进先例 GEN-4/7/8/V2-16 同款）：矿脉计数
  （水下深石不再被雕 = 靶格增：coal 3356→3380 / iron 1631→1649 /
  gravel 1015→1017 / diamond 96 不变）；cave probe 精确钉（96×96 seed1
  final 10296/17/4/p50 419，legacy 15847/33/23/45；seed9 final
  15529/8/0/870；seed42 final 17028/9/3/359；聚合 final 42853/1044777 =
  4.10% 在带）+ **smallCells 方向钉 per-seed → 聚合（7 < 101）**【水下洞
  是干洞组件的 26-邻「胶」，去胶 = 干洞系碎裂（seed9 legacy 组件
  25→40），per-seed 方向不再恒成立——设计性质按世界级聚合执法，密度带
  纪律孪生】+ 32×32 小样密度 4.05%→3.18%（floor 0.04→0.03，96×96 聚合
  = 权威）；身份测试 {4,0,0}（全水下 = guard 区 0 雕，噪声无钉价值）→
  探针验证全干 {4,0,5}（carved 212）+ 专用 guard 节（湿 chunk {5,0,4}
  223 水下列：band 全 y 谓词 false + 地形格非 air）；P90 熔岩溢出（排水
  detour 水下段移除：total 707→553 / late 273→222 / churn 3→2，**终局
  普查 basin 18 / buried 260 / overflow 72 全不变** = 湖契约完整）。
- **双门保留为防御层（引擎，像素冷）**——共享谓词 `fluidDeepLightNoop`
  （fluid.hpp/cpp）：上方累计光衰减（**自格向上早停**——v1 自顶向下 127
  格/格 = 70k 读/tick 门内捕获 → ~10 读；LGT-2 统一式，干格
  max(1,opacity) 保守化）≥ kMaxLight=15 ⇒ 该格及以下 sky 两态皆 0 + 水非
  发光 + 垂直 ±15 发光带（带外交深发光 = 记档残差）——**门 A = fluid
  light 队列**（列全改格皆深水无光 ⇒ 不入 m_fluidLightPending）、**门 B =
  setFluid 标脏**（World::setMeshInvisibleProbe，overworld only——nether
  发光熔岩 / End 无流体 = 未绑逐位 legacy）；谓词 v1 缺陷门内捕获（查
  「当前态是水」——air 相位 code==0 全拒门空转，hhgate 定案 ⇒ 改「当前
  非方块 + 几何判」）。对 no-churn 世界位级冷（不触发 = legacy 路径），
  零 sim = 活玩深水 churn（玩家自挖深沟）的 worker 工减免面。
- **dmo 手术工具 `tools/demo_worldspec_patch.py`**（demo_fly_patch 孪生：
  pinned 10-B gzip + level 6/memLevel 8 + sort-keys compact + integral-int
  notation + no-op 字节 parity 自检）：**committed dmo 两形并存**——C++
  规范形 `\uXXXX` 转义（json.cpp escapeString，批⑧宫殿）vs python author
  形 raw UTF-8（批⑨–⑪ hint CJK）——parity 按文件检测形（payload 非 ASCII
  字节判 raw），选错 = 32-B 漂移当场 FAIL（本门捕获）。
- **tests**：ViewDistanceWorldSpec（absent/合法 4/16/64/闭集 7 键/fresh+
  save 拒收/越界族/非整数族/serialize 往返 + absent 无键）。
- **probe 面（永久，probe-gated 零 sim）**：hhfluid（每 tick 改格数 +
  %30/%30==15 双相位全格样本）+ hhcol（改格列全列 stack 剖面 y0–61，
  流体+块）+ hhgate（门判定，每 300 帧首 8 格 S/K）——churn 定案族的
  in-tree 工具（PITS 489⑥ /tmp 工具族先例）。一次性诊断面（TEMP-BAKE
  原烘焙 dump / TEMP-TRACE 五列逐拍 / hhcolall 全盘普查）= 门内定案后
  已撤净。

### 门（验收数据）

- **pace 平线（用户面判据）**：palace 全片 **19.4 s / 397 sim-fps 均值**
  （6× 名义 21.4 s）——pre-crossing 中位 580、post 中位 215、仅填盘瞬态
  （f6400-6600，197 列生成爆发）一次 68；修复前 = 107–150 s、永久
  9–10 sim-fps 悬崖（36×）。
- **churn 判决**：TEMP-BAKE 原烘焙（海平面 y34 + 海下洞穴）+ TEMP-TRACE
  五列逐拍（A/B 相位 + 侧渗馈送）+ hhfluid 稳态 31 格/tick（薄膜类，
  33/33 样本全变 = period-1 自颤）；全盘 1159 散落列 / 6830 水格普查 =
  管线几何（已随 guard 消失）。
- **S2 十四支 ×2**（battery：10 guide + 4 canary）：终帧截图 RAW EXACT +
  savenorm EXACT（零 sim 面执法：cave guard = 世界生成面但 demo 区 =
  spawn-clear 无洞 = 流体 journal 位级不变；churn-steady 门 = 纯 work
  skip = 流体态位级）。
- **sim bump 首验**：HEAD 二进制（sim 2）拒收 sim-3 dmo = 点名
  「demo sim 3 != this build sim 2」；旧 dmo（sim 2）新二进制点名拒收 +
  --demo-force rc 0（逃生门回归）。
- **跨树 savenorm 有界审计**（新 vs HEAD 二进制，f60 无输入 + palace
  终档）：diff = 恰海下洞穴 fluid/terrain journal 格（白名单逐格审计，
  demo 区 + 玩家态 0 diff）。
- **性能 A/B**：用户面 = palace 19.4 s vs 107 s（5.5×）；OW 900f 无输入
  g139 双树 median 同档 + changesApplied 逐位（跑批后补）。
- **S1**：f60 无输入 ×2 RAW + savenorm EXACT（洞穴深 y17+ = 视图外 →
  截图预期位级不变；变则重锚记 PITS）。
- **全测试 3048/3048**（-Werror 0 警告）+ --list-demos 交叉检。
- 交图（宫殿升空尾帧）用户目检。

### 偏离记档

- **churn-steady 门 = ≤1 tick 相位滞后**（非可证 no-op）：period-1 自颤
  格的光/网格 work 跳 = 既有 20 Hz 颤动降为 10 Hz 相位滞后（水面边缘 +
  水下暗光，demo 相机 34 块外零像素差 = canary RAW 执法；活玩 = 用户
  目检面）。首触/收敛末格/游戏代码 setFluid 全照常 = 非颤动面位级不变。
- **海下洞穴移除**：活玩的海底探索面变化（水下无洞 = 实心海床）——
  用户实机裁定面（12-11 报障的根修，批内定案）。
- **cave probe 设计带**：96×96 聚合密度 4.79% → 4.10%（带内，近下沿）；
  smallCells 方向钉 per-seed → 聚合（水下洞 = 干洞组件的 26-邻胶，去胶
  碎裂，seed9 legacy 组件 25→40）；32×32 小样 floor 0.04 → 0.03（小样
  方差，96×96 = 权威）。
