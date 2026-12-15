# v3.52.0 demo 重拍批——⑤ guide_food 全链农耕重拍（门 244，11-25）

> V3-24「4.0 预发布 demo 检查」批量 9 支的第二支（day1 ⑤种植与进食）。
> 用户 11-25 实机验收第一支后提三条本支诉求 + 两条相机报障（重拍中反馈），
> 全部本版内兑现。banner 维持 3.52.0（重拍批无版本号语义，逐支单独提交）。

## 用户诉求（11-25，guide_food 专属）

1. **种植阶段要体现**——挖土、拿种子、开垦、种下去（不能一上来就长在地里）
   → 场景手术：16b 原 24 株预种麦全清（journal → air 空田）+ 5 格凸起泥土条
   （(7,54,0) + (8,54,-4..-1)，石 → dirt——**齐平版射线被邻石顶面遮挡否决**）
   + h0 预置 wheat_1×5（麦种 bootstrap：项目无野麦，16a prepared-start 先例）。
   demo 链 = 挖土 5 → E 泥土变耕地 ×5 → 放耕地 5（条带留空 = 结尾「下一代
   耕地已备好」面）→ 田北行（2..6,54,-4）种 5 → 生长 → 收割 → 面包 ×3 → 吃 ×2 → 饱了即收（用户 11-25 第三轮：吃完的 360° 巡视「没必要」= 砍，终态面 = 满饥饿条 + 手里麦/面包 + 田景）。
2. **生长阶段可加速** → 新 demo 面 **`growth_speed`**（dmo world-spec 场景形
   可选 strict int 1..8，absent = 1 位级）：cropGrowthSteps/saplingGrowthSteps
   尾参 paceFactor（ticks = 区间/pace，钳 ≥1；roll 值不变 = 高速档通过帧是
   基础档的确定性超集）。m_demoGrowthPace 会话态零 format，**sim 不 bump**
   （旧 dmo 无字段 = 位级；新 dmo 旧二进制 strict 拒收 = 门内 boot 实证）。
3. **底部按键提示逐 beat 定制**（不用教学默认「W 向前/砍树」）→ 新 demo 事件
   kind **`hint`**（panel_click 16a 先例）：author 独占、strict 字符串 ≤24
   码点 + 字形安全 fail-fast（可打印 ASCII 或 kCjkGlyphs 成员，否则 init
   命名拒收 U+XXXX）、replay 底部中线渲染（教学行同位）、net --script 命名
   拒收（40B 无文本字段）、**表现层不入哈希**（D21 孪生）。replay 期教学
   系统休眠（runDemoReplay 置 m_tutorialEnabled=false，D12 扩展——会话旗
   零 format，demo 永不回写红线不变）。10 条提示全在 471 字形表内（缺字
   措辞规避）。

## 重拍中的相机双修（用户实机 11-25 第二轮反馈）

1. **旋转卡顿**——sweep 初稿 50 步/600-1600f = 每 12-32 帧 12-13px 一阶
   （可见楼梯）。mining 验收口径 = 3 帧一拍 → `sweep_gradual` 默认
   steps = dur//3（显式 steps 保留兼容）。
2. **视野突变/侧边沿着方块**——双根因（门内密拍截图实证）：
   ① **walk_leg 单帧 auto-face snap**：走位前相机一帧硬转到走路方向
   （最多 180°），beat 再转回目标 = 玩家侧身走向目标 + 两连甩头。
   修 = `walk_leg(face=...)`：**平滑预转**（2 rad/s 档）后**面朝目标行走
   路**（键 = 走路方向相对面朝的 w/s/a/d 自动选——平移走位），挖/放/种/收
   全程面朝方块（mining 视觉语言）。face=None = 走路方向（旧语义，现已平滑）。
   ② **look_ground/look_point/place_at/place_ahead 单帧全量瞄准**（19-58°
   瞬间低头/甩头）→ 全部改插值（同 look_gradual 档），place 类 RMB 改在
   瞄准落定 +25f。
   附带结构坑：渐进瞄准改动放置时序后 beat 帧计数落后 DSL cursor → 后续
   beat 堆叠（末格耕地静默没放成，h2 余 1 实证）→ place 类 beat 后
   `f = g._now() + N` 重同步。

## 门 244（全 PASS）

- **3040/3040**（+9：V325Demo 6【hint codec round-trip / 拒收族 7 面 /
  author 时间线 + 拒收 / script 拒收 / inject 零模拟面 + 出参缺失点名 /
  growth_speed 形守卫 8 面】+ Growth pace 3【pace1 位级 / 超集性质 /
  钳 1 除零腰带】）；`-Wall -Wextra -Wpedantic -Werror` 恒 0 警告。
- **author ×2 字节恒等**（growth_speed 入 dmo 后）。
- **S1 ≡ base20 247963 B** ×2 逐字节 + 槽不创建（菜单面冷）。
- **S2 ×2 RAW + savenorm EXACT** + 终态钉：hunger 17/sat 11/hp 20 /
  h0 麦×1 / h2 面包×1 / 网格净 / 田北行空（5 株全收）/ 条带耕地×5 /
  实体 0 / pos (6.58,54,-2.42)。麦粒×10 算术 = 5 株全 wheat_7（未熟株会
  掉 wheat_1 现形）。
- **空闲审计 max 静帧 0f**（--screenshot-every 30 全长 386 拍，像素恒等
  段零——户外太阳恒动）。
- **生长视觉臂**：beat sheet 12 拍（P0 开场→P9 收尾，stage 跳变可见）。
- **canary 4 ×2 新树 RAW + savenorm EXACT**；跨树（tm_v351 v3.51.0）
  savenorm EXACT，仅 example/tutorial_fly 差 `.player.tutorial.id` 一行
  （**教学休眠的预期偏离**：demo 动作不再推进教学步，D12 扩展记档）；
  跨树 RAW 差 = 表现层时代差（第三人称相机 v3.52 后续批 + 教学行休眠 +
  Speed 行）——sim 面全冷。
- **solo 非 demo 跨树 RAW + savenorm EXACT**（教学正常面冷）。
- **性能 A/B 同档**（OW 900f 三窗：new upd med 0.689/0.477/0.484 ·
  0.736/0.679/0.619 · 0.623/0.630/0.629 vs old 0.699/0.680/0.715 ·
  0.620/0.652/0.639 · 0.601/0.635/0.641 median 交错 + render/swap 同档
  14.9）= hint/growth 面 demo-gated 结构零成本。

## 门内捕获（PITS 440 十坑）

① 齐平 dirt 条射线被邻石顶面挡（抬升 1 格解）② 反向走跳残速过冲 0.45m
（转向后 30f settle 解）③ 同排相邻 cross 块遮挡播种射线（南侧站位平行
射线解）④ E 面板 out 每点击只合 1 份（1:1 配方 N 份须 N 轮，网格残留
关面板不退回）⑤ 磁吸 2.5m 是范围非拾取距离（远端拉取 200-700f 蠕动，
per-dig 驻留解）⑥ `$((n+500))` bash 陷阱 ×2（python 变量 n 非 shell
变量 = 跑成 500 帧）⑦ walk_leg 单帧 auto-face snap（face= 平移解）
⑧ 渐进瞄准改时序后 beat 帧落后 cursor（_now() 重同步解）⑨ serialize
漏写 growth_speed（前期全部「pace 6」参照跑实为 pace 1，M pin 整体作废
重钉）⑩ C++ raw string `R"json()"` 定界符与 JSON `})` 撞车（字面量
提前终止，字节级修）。

## ⑥ guide_regen 重拍（门 245，11-25/26）

18344f（5:05）→ 2548f（0:42）。用户 4 轮实机反馈逐轮兑现：①瞭望减半
②「不要老是瞭望左右转，回血前后视角不需要动」= 除落地后一次转向外全片
无扫视（P3 回血观看 = 视角钉柱底静止）③「瞭望转向太慢加速一倍 + 一开始
瞭望 10s 内完成」= P0 单向一扫 500f（0.3 rad/s）+ 落地转向 195f ④「回血
完成后静止很久」= P3 1400f → 500f（静止段纪律：末事件 tick2 + ~5s 确认）。

**16b 隐藏 bug（探针捕获）**：回血门槛 = 饥饿 ≥6（config
`regen_hunger_threshold`），不是「吃饱」18 → 原版顺序（摔 → 看 40s → 吃
面包 → 等回血）里两跳回血在吃面包前 f3600 就完成（进食 f4212）= 面包纯
道具、叙事断裂。重排 = 摔 → 落地即吃（进食道 1307-1403，tick1 f1530 其后
18f / 本支最终版 tick1 落进食道后）→ 静止看 tick2 → 收尾。

**落地 honest re-anchor**：(10.5, 54, -10.087)——v3.36 矢量走位模型 author
的 hold 与 16b pre-v3.36 模型 pin（-10.04）差 0.05m；跨版 pin 不搬运
（PITS 436 续篇）。

5 条动作面提示（零鼠标术语，教程同款惯例）：受伤与回血 / 走下高台，掉 2
颗心 / 吃面包回饥饿 / 饥饿满了会回血 / 回血完成（站/柱/摔/饱/够 缺字措辞
规避）。

门 245：3040/3040 沿用（零 C++ 变更）+ hp 轨迹探针（f750 18 / f1530 19 /
f1770 20）+ 终态钉 hp20/饥饿19/sat3/h0 面包×1/实体0 + 空闲审计 max 静帧
0f + S2 ×2 RAW/savenorm EXACT + 0 错。PITS 441 三坑。

## ⑦ guide_house 重拍（门 246，11-28/29）

18875f（5:14，v3.34.0 16c 首版）→ **17396f（04:49）** = D2 施工序全重做（保尖顶）：
t1 17 → t2 17 → **床链 3**（工作台 craft t 0.8914 夜窗前置 → 床 place → sleep 门中座
t 0.9236 ∈ [0.5,1.0) 编译期 loud 断言）→ lift 脚手架 2 → ring 18（**窗洞：ring 后 slab 前**）
→ 窗挖 5 → slab 12（屋内仰蒙）→ band 4 → ridge 2（尖顶 30+4+2 保）→ 脚手架拆 2（净零）
→ **DOL 南落收**（终姿地面，crown 零 stray）。本支是**测量驱动建造编译的首支**：
零手写坐标——一切瞄点/站位/走位由编译器生成、游戏当预言机（判据 = `--probe` 的状态
判据非像素、逐拍审计对账）；架构/门 R1–R7/推导细节**全引
`docs/V3-26-BUILD-AUTHORING-ARCHITECTURE.md`（§0–§24 = 权威）**，本节只记结论与数字。

**走位档位表**（RESID = claim 的实测残差；tier 规则 = 自最近 pin 起链上最坏档；
RANK：fixed < odometry < climbed_end < climbed_coast < dropped < dropped_open <
fall_inplace < dropped_open_land【最坏】）：

| 档 | RESID | 出处 |
|---|---|---|
| fixed | 0.0000 | clamp 写坐标 |
| odometry | 0.0000 | 600/600 端口标定（模型↔游戏同 pose） |
| climbed_end | 0.0005 | step 写坐标 |
| climbed_coast | 0.0005 | step + coast |
| dropped | 0.0000 | 撞墙 flush 写坐标 |
| dropped_open | 0.0000 | hh_dropopen n=4（11-29） |
| fall_inplace | 0.0000 | hh_inplace n=4（11-29） |
| dropped_open_land | 0.0122 | hh_dropopen_land n=4（开放着陆 = 仅 final_close 消费） |

**v69 终数（落树基准，`assets/demos/guide_house.{dmo,timeline.json}` + index 17396）**：
84 拍 | 审计 84 OK / bad 0 / stray 0 / FINAL missing 0 extra 0 | **sleep 三效果断言绿**
（Slept 行 f6249 / respawn = 床中心 (5.5,54.5,−5.5) / time 0.359611 = 睡后公式逐位）|
终态 14/14（66 格层分 18/12/30/4/2、demo 域零 stray【地下 107 = 场景世界动力学，
零事件 control 逐格恒等 = PITS 390 带】、7 teardown drops 逐个点名、守恒
83 = 结构 65 + drops 7 + 库存 8 + 床配方 3【planks 3+wool 3，wool 3→0】、hp 20 /
hunger 9 / 终姿 (2.7964,54,−0.522)）| 空闲审计 max 静帧 **0f**（549 拍 @30f）|
**×2 RAW EXACT（457576 B，1362×744 同几何）+ savenorm EXACT（3763 B，845/18/5/36）**|
**src canary 16/16 EXACT**（本批 9 个 src 诊断面 = 零 sim，worktree 619ca5f 旧树
4 demo ×2 新≠旧）| **零级联证书 45/45**（后缀 claim vs v63 参照 max diff 0.0000 m，
整族继承 v63 游戏实证）。

**关键标本（轮史 v58–v69，推导全引架构文档）**：悬挑块 = 墙（模型曾允许穿越，
PITS 442）/ 负坐标列中心 c+0.5（409 族第三次，伤及 perch 判活，PITS 443）/ 池截断 =
静默过滤器（R6 三现形，PITS 445）/ 帧相位错配（open-fall 逐帧镜像 tick 序，
(A) 整数帧 ledger max|signed| = 0.0000，PITS 448）/ **交互几何三门独立**（bed gate b：
reach 4.09 与 clearance 全绿、脚距 3.157>3.0 仍静默 no-op，PITS 453）/
**step-up 分支悬崖**（0.02 起点偏移翻转 clamp 事件 = 0.2m 错位，防御 = 零级联证书，
PITS 455）/ 测量仪器偏差（PITS 449）/ picker ∩ 可创作性（PITS 452）。

### ⑦-v2 装门装窗（11-29/30，用户实机验收轮）

"门和窗户还没安装上去，直接初始就给这些物品" ⇒ 84 → **91 拍**，17396f → **19459f
（05:24）**，终态 66 → **73 格**：
- **内容面：新块 `door`（木门）**——数据驱动零核心：wood 声族 / hardness 1.5 /
  opaque / drops door；程序化 16×16 纹理（既有 138 tile 字节恒等）；**atlas [0,13]
  空格零移位 179→180**（禁扩 atlas = 字体 v-UV 重缩放白名单不开二度）；图标 = 块纹理
  回落（项目惯例）；测试 re-pin 5 面（atlas×2/FNV/census/sound）净零 3040/3040；
  canary example RAW+savenorm EXACT（door 不在 canary 世界 = 内容面冷，结构免疫）。
- **场景手术**（幂等构建器）：+glass_pane ×5（h3）+door ×2（h4），木板 83 不动。
- **demo +7 拍**：窗玻璃 5 拍插**窗挖后 / slab 前**（全程 ring 顶 feet-57，位级同族）；
  门 2 拍（底扇 (4,54,−4) → 上扇 (4,55,−4)）**移到拆净之后殿后**自平台落位——
  门先装 = 实体门封入口、builder 被困平台南侧（PITS 461）；上扇 crown 不可瞄
  （ring header 遮挡缺口列）= 只能自下经底扇 +Y（PITS 462）。
- **终态 73 格 = 54:19 + 55:18 + 56:30 + 57:4 + 58:2**；守恒 83 = 65+3+2+13——
  **5 窗洞 debris 装玻璃时被磁力吸进库存**（builder 在窗上方 2 m < 磁吸 2.5 m；
  终态实体口径 = magnet 化非 despawn 化，PITS 463）；地面余脚手架 drop ×1 件。
- **验证全绿**：probe 91/91 OK / bad 0 / FINAL missing 0 extra 0 / sleep 三断言 PASS /
  终态 14/14（73 口径）/ 空闲 max 0f / **×2 RAW EXACT（524502 B）+ savenorm EXACT** /
  零级联证书 25/25（idx 38..62，max diff 0.0000）+ 28 拍脱离 loud 清单 /
  `--list-demos` 交叉检 OK（index 19459）。
- 门内捕获 5 坑 = **PITS 460-464**【证书按相位切非按 cell 切（窗格双放置标本）/
  门先装困 builder / 上扇 +Y only / 磁吸 debris 口径 / index 重序列化格式漂移】。

## ⑧ guide_palace 全修重拍 + 节奏族（门 247，12-01/03）

15347f (04:16, v3.35 首版) → **v6h 17899f 04:58 + scene time 0.68 + dmo speed 6 默认**：

- **四改点**（11-30 用户定案）：①塔去飞行（S1 脚手架入场净 0 + 墙顶环
  pass-first-place-later：SW 2m 南绝对瞄 / NW·NE 过角后 1.3-3m 座位绝对瞄
  180° one-off / SE 走落前座位 place_ahead——角塔挡通路实证 PITS 465）
  ②t2 连续化 A 外侧线（11-30 裁决：连续外侧走位 + 逐块同形瞄 + 零逐格
  重瞄；NW 角 = 1m 西侧偏 + 1m 南座位 detour——v5 "内核异常带" 复核 =
  作者侧定案：'w' 步入角块 (1,54,-11) 北面楔死 1485f + 西列计划墙顶线
  x1.52 但 builder 在地面 y54 + 朝西 'a' 横走 = 纯 +z = 角块封死；
  "振荡" = dmo 自带 ±41px hunting burst 6 组等幅反号对（作者 yaw 模型
  分叉）；内核逐事件精确忠实 k=0.0025 rad/px 算术级命中（−628px =
  +π/2.0000 / +389px dy = pitch −1.500000）+ pv6≡pv8 savenorm EXACT
  （用户游戏并行负载下位级恒等）= 内核 100% 无罪）③结尾航拍 ×2 + 四面
  巡视 + SE 落地 ④门洞 4 door 双层 (8/9,54/55,-1)。
- **v6→v6f 五轮测量驱动 probe**（pv9-pv14，游戏当预言机）：S1 入场 pin
  实测 (0.441,-0.923)/(0.864,-0.923) + SW coast pin (1.168,-2.408) + 西列
  线 x1.5→1.17（NW t3 player-overlap 0.047m 角 clip 根）+ 东走线 x14.7
  内缘 support-0 坠根 → x15.5 + SE 座位 z−2.5→−2.25（ramp 过冲 +0.75
  吸收 PITS 466）+ walk-off face 显式 + fall dwell 60f（door 首 chunk
  空气重叠根）+ 落点 pin 实测 (17.447,-1.933) + 门线/S1 线 z0.5→1.0
  （1mm flush 楔根 PITS 467）+ S1 挖 hold 4→1（穿透 3 格根 PITS 468）。
  v6f 终态 11/11 PASS（104 块零 stray 净 0，终姿 d0.144，time 0.778861
  精确）+ ×2 save RAW A==B + savenorm ≡ pv14 + 空闲 max 静帧 30f。
- **节奏族**（用户 12-02/03 三轮裁决）：a) "120fps 烘进 dmo" → 否决
  （PITS 471：dt = 移动积分时间步，首分叉 f960 实证）b) dmo world-spec
  `speed` 字段（growth_speed 先例逐字：scene 形 only、strict 闭集、
  absent=1 位级、消费 = 回放初值【CLI --demo-speed 保显式覆盖】、滚轮梯
  从字段值起）+ **speed>1 ⇒ 演示循环 vsync-off 热循环**（window.cpp:79
  唯一 swap-interval site 现状 = config-only；新 Window::setSwapInterval
  运行时面 + 循环出口 config 值 restore；pacing-only sim 位级）c) 先决
  实测：本机（DISPLAY :0 = 用户 session，eDP 1366×768 60Hz + BDW GT2）
  demo 真实负载（1280×720 vd80 + 雨 + 运动相机）= **11.5fps
  render-work-bound**（87ms/帧，远低于 vsync 面；用户 perf 1.2ms =
  perf_gate_config 轻载面）⇒ 2× 本机 27.7min 任何 speed（渲染工作上限，
  pacing 只等待不加速）d) **阶梯扩 {0.5,1,2,3,4,6} + N 捆绑 pacing**
  （用户 12-03 裁：本机观看痛点只能 N 捆绑解）：整数 speed {3,4,6} =
  每渲染帧 N 个 sim 帧（render/swap 移到每 N 帧 PITS 474；pacing 公式零
  改自动正确）；2× 保热循环路径不动；0.5× 保原样（容量面，渲染瓶颈机
  物理不可行，KNOWN_ISSUES）；**触摸板滚轮去抖**（用户实机追加：3-10
  事件/1-2 帧突发 = 一划跳几档 → 接受步 sim 帧间隔 ≥9 窗内丢弃
  PITS 475；纯函数 demoWheelStepAllowed 单测孪生）；**确定性门 = 6× 全
  片 probe save 逐字节 ≡ 1× probe save（p18x/p18v RAW EXACT——机制命根
  判据实证）**。
- **呈现修**（用户 12-03 两项定案，收官轮）：scene time 0.25→0.68
  （committed scene 字节级文本手术：gzip 容器孪生验证 + json diff =
  /time 单字段 21323 B 同尺寸）：黄昏开工 t1 (0.705-0.861) → 夜砌墙 t2
  (0.861-0.017) → 黎明装门 (0.083-0.110 ≥0.02 白天线) → 白天巡视 tour
  (0.110-0.177 ⊂ [0.02,0.45] 整段)；save time 新终值 0.177194。结尾广角
  （替 2.5m 贴墙近距航拍——"宫殿啥样"缺口）：fly 拉升 25m（feet
  54→79，4m/s×375f）→ fly-out 23m 南到轨道点 (9.5,79,24)（宫殿中心
  (8,-6) 的 30m 半径；102° 水平 FOV vs 宫殿 18.6m 对角 31° 角宽 = 71°
  裕量，fly 弱转向 ±1m 抖动吸收）→ 360° 环绕 400f（100f/象限 = 用户
  90-120 带，sweep 3f 拍）→ fly-in 23m 回平台正上方（降落必须落平台
  y54——平台外地形高未知 9m 坠伤族 cut）→ 受控降落 25m vel 0 → SE 落地
  (8.55,54,3.8) pin 不变；B 侧车 [20,15535,17274]；fly 腿
  no-registration = walk_leg(fly=True) 不更新模型位，fly 腿后手动 pin。
  总帧 19039→17899（结尾 3564f→2424f）。
- **开放项（呈现修恢复轮）**：p17A（v6h + scene 0.68）终态 8/11——S1
  挖净 tap 命中 S1 但 break 未执行（唯一变量 = 昼夜：夜态成功/晨态失败，
  PITS 476 时间相关异常嫌疑）⇒ 当前树宫殿 dmo（speed 6, 17899f）带 S1
  stray (0,54,-1)，恢复轮首查。
- **测试 3043/3043**（speed 字段 +2：SpeedWorldSpec/SpeedSerializeRound
  Trip；N 捆绑轮 +1：WheelDebounceAndBundle；PlayerNextSpeedCycle 6 档
  重钉 / SpeedLabel x3/x4/x6 / 词表 {3,4,6} 接受 + {3.5,5} 拒收扩面）。
  **canary 16 矩阵全 EXACT ×2 轮**（speed 字段轮：跨树 8ae7ba3；N 捆绑
  轮：跨树 = 含 speed 面的 pre-bundle 二进制；canary 4 全 fresh 形 =
  字段结构性不可达 = 位级冷）。
- **本机墙钟表**（config_probe 320×240 vd8，1800f 短窗 + 6× 全片实跑，
  BDW GT2 热态振荡——短窗 vs 持续 run 机速差 100× PITS 473）：1× 58.8 /
  2× 90.0 / 3× 169.8 / 4× 222.2 / 6× 321.4 sim-fps（短窗；1× = 60Hz
  vsync 封顶，2× = 热循环 >60，3/4/6 = N 捆绑线性）；**6× 全片 17899f
  实跑 = 1318s ≈ 22min（13.6 sim-fps = 持续节流态）**——短态外推 0.9min
  vs 持续实测 22min = 热振荡区间，报双值。
- **落树**：三件套（guide_palace.dmo 15671 B world
  `{"name":"guide_palace","speed":6,"type":"scene"}` dts 1/60 位级 +
  timeline 2247 actions + fly_toggles [20,15535,17274]）+ scene 0.68
  手术产物 + index length 17899 格式保真单行 + --list-demos 交叉检 OK。
  src 面（未 commit，验收后归用户）：demo.hpp（rung 表 6 档 +
  demoFramesPerRender + kDemoWheelStepMinGap/demoWheelStepAllowed 纯函数
  + DemoWorldSpec.speed + worldSpeed()）/ demo.cpp（parse 闭集键 + 词表 +
  serialize 缺省位级 / nextSpeed 6 档 / label 通用 %g）/ main.cpp（CLI
  词表 + help）/ game.hpp（m_demoVsyncOverride + m_demoLastSpeedStepFrame）
  / window.hpp+cpp（setSwapInterval + vsyncConfig）/ game_init.cpp（字段
  初值消费 + vsync 条款 + 出口 restore + 观众去抖 + 每 N 帧 render 捆绑）；
  tools：demo_author.py（speed 参 + 6 档 assert）+ build_guide_palace.py
  （speed=6 + 广角结尾 + 全 pin）。

## ⑧ Round 8（12-03）：v2 因子定案 + 保底路收官（门 248）

- **因子定案 = (b) 物理路**：上游 key 帧审计 40/40 hold 的 dmo
  key_down@A / key_up@U 与 timeline 逐帧精确一致（author 展开零 bug）
  → hold 有效长度偏差全部 = 引擎物理（from-rest ramp / step-up /
  release coast 1.75-m）× 走位模型误差（±0.4-1.2-m）。PITS 479。
- **probe 三连**：pv2q 37/50（eave 21 全锁 = DDA 验证 aim ×3 行 ×7
  站位 + ground 16）/ pv2q2 37/50（stale fall-rest pin 根 = pv2o 值，
  真 fall rest z-8.3647 被 8-f 走位段吞没误认 -8.82，PITS 477）/
  pv2q3 37/50（line B 踩上 z-7 檐行 = ridge walk 位结构不可达，
  PITS 478）→ 37 < 45 = 保底路触发（用户预先授权）。
- **保底路 = scene v2.1 + demo 37 块**：gen_palace_v2_scene.py
  ridge 5 + cap 8 移入 spec 预建（gold_block 9 = 幂等 ×2 字节恒等
  md5 133fbc5518000febe521e57f4c1f19b2）；demo 缩到实测锁定 37 块
  （door 4 + glass 12 + eave 21）= **7572f 02:06**（903 actions /
  RMB 37 / timeline md5 e76ce84fe8ee2596373b5cbc0bbed8b0）+ 屋顶
  结尾（L1 顶起飞 18-m 升 + 360° 广角扫视 + shift 降落，零飞行
  位移敏感腿）。终态 = 完整宫殿（scene 13 + demo 37 = 50/50）。
- **pv2r 全链**：50/50 0-missing 0-stray 0-材料错；save 三连
  ×2 RAW EXACT + 6×≡1× 逐字节 + ≡ 首 probe（12351 B）；空闲审计
  252 张 0 同态对 ≥180-f PASS（太阳恒动）；交图 6 张
  opencode-sessions/palace_v2_preview/（glass f1590 / door f1890 /
  eave f4170 f6060 / aerial f7020 f7380 + references 3 参照）；落树
  guide_palace.dmo 6370 B（fly patch 5 B taps）+ index length 7572
  格式保真单行 + --list-demos 交叉检 OK。
- **PITS**：476 标「路径随 v2 重设计移除」+ 477/478/479 三条新坑
  （段吞短 hold / 檐行 step-up / flight 三因子 lottery + (b) 定案）。
- **遗留（未来 50/50 全 demo 路若重启）**：ridge 只有 flight hover
  （y56-58 侧位 2-m）或北侧越顶可行；cap 4 角 = coast lottery 须
  per-leg probe re-pin；from-rest 走位标定表仅覆盖 chain-coast 入速
  域（PITS 479 纪律）。
- **vd32（960×540 world.view_distance=32，g139 perf 树手动镜像 demo 循环
  三计时点——PITS 391⑤ 复现）**：短窗（f300-1200）upd med **0.120 ms** /
  末段（f6900-7500）upd med **0.134 ms** / render med **0.60 ms**（6× 热
  环 vsync-off，Mesa；540p vd32 = 轻渲染面，sim 位级与 1× 逐字节同）。
- **Round 9 结尾机位重做（12-03 夜，用户验收：「最后视角太近看不到全貌，
  停得远一点，必要时飞起来站高处某个角度」；基座银色不再换）**：中段
  前缀逐字不动（judge 前 15 stable 段 pv2s≡pv2r 逐字 = 前缀位级最强形）；
  结尾 = L1 起飞位（11.107,62,-8.364）**510-f 升 34-m 到 y96**（台基顶
  y56 上 40-m）→ **东飞 22.6-m（203-f 含 FLY_RAMP）+ 南飞 24.8-m（209-f）**
  （≥15-m 腿 = PITS 479 可靠域）→ 实测停驻 (34.5396, 95.999, 15.7837)
  【SE 3/4 向，斜距 49-m，yaw 48.4°，pitch −48.9°，coast 漂移 +0.84/−0.62-m
  由终 look 重瞄吸收】→ **135° 慢弧扫（sweep_gradual 81-f = 1.5-rad/s
  档）滑入** → look 皇宫中心 (8.5,59,−6) 精瞄 → **420-f（7-s）静止尾**
  （PITS 441③ 尾段纪律，空闲审计豁免）；**判据 = 精确投影验算**（8 角
  点→屏幕）：bbox 363×265-px = **28.4% 帧宽**（≤70% ✓）四边留白
  447/470/355/101-px 无裁边 ✓ 上下天/地余量 ✓；**新 length 8009-f
  02:13**（index re-pin 格式保真单行 + --list-demos 交叉检 OK）；pv2s 全链：
  50/50 0-stray 0-材料错 + save 三连 ×2 RAW + 6×≡1× 逐字节 + ≡probe
  （52964 B）+ 空闲审计 266 张 0 同态 PASS【2 全黑帧 = Mesa 无头读回
  竞态 PITS 411⑥ 族，排除后判】+ 交图重交（05_aerial_hold_f7740 新
  全貌静止帧 + 06_slidein_f7290 滑入途中帧，01-04 保留）；零 C++ /
  场景 md5 133fbc55 未动 / 3043 与 canary 维持。
- **Round 10 机位高度减半（12-03 深夜，用户裁决：「高度太高了，同样的
  位置高度减半 20m 试试」）**：水平位不动（东 22.6 + 南 24.8 腿逐字
  沿用 = 停驻 xz 与 round 9 逐位同 (34.5396, 15.7837)——水平动力学
  与 y 无关的铁证）；升空 510-f→**210-f**（14-m：62→76 = 台基顶 y56
  上 **20.0-m**，space 恒速 0.06664-m/f 标定域零误差实测 75.9998）；
  终 look 重瞄皇宫中心 → 实测 **pitch −28.9°**（yaw 48.4° 不变）；
  扫弧 135°/81-f + 420-f 静止尾全沿用；**判据（精确投影，零微调轮
  一次达标）**：bbox 534×292-px = **41.7% 帧宽**（40-60% 目标带内，
  round 9 的 28.4% 翻倍）+ 8 角点全帧内 + 四边留白 360/386/274/154-px
  无裁边 + 上下天/地余量 ✓；**新 length 7709-f 02:08**（index re-pin
  + --list-demos 交叉检 OK）；pv2t 全链：50/50 0-stray + 前 15 stable
  段 pv2t≡pv2s 逐字 + save 三连 ×2 RAW + 6×≡1× 逐字节 + ≡probe
  （52951 B）+ 空闲审计 256 张 0 同态 PASS【1 全黑帧 f6480 = Mesa
  读回竞态 PITS 411⑥ 族，排除后判】+ 交图替换（05_aerial_hold_f7290 +
  06_slidein_f6930，01-04 保留）；零 C++ / 场景 md5 133fbc55 未动 /
  3043 与 canary 维持。

## ⑨ guide_materials v2（门 249，12-03/04：宫殿 v2 范式重做——场景 = 完整参考，demo = 最后部分）

- **规格**：场景 = 7 biome 床（allium/wood/cactus/snow/iron_ore/wool/
  glowstone，x9..21 交替 z−15/−13）+ 标本墙（stone_bricks x11..17 ×
  y54..56 × z−8，21 格）+ 7 槽 air (11..17,55,−7)；demo = 7 循环（破 1
  件 → 磁吸 → 上墙，列 1:1）+ 结尾（完工墙第三人称缓巡 + 近景静止 +
  「收集成了」）；SURVIVAL + 木镐 h0；真实挖掘时长（1.5×H/speed，错工
  具 ×0.1——裸手挖非 fast 族 + 镐只挖 fast 族 = PITS 484）。
- **probe 谱系（mm2a→mm2j 八轮）**：mm2a/b/c 走位根因族（via 贴墙/正交
  腿干扰/凸起）→ mm2c 部分收敛（1/7 破 1/7 上墙）→ **mm2d 死腿定性 =
  场景无 journal 格 = worldgen 默认非 air**（PITS 483：走道显式 carve，
  场景 v2.1.1 md5 9186c948）+ 挖掘时长错（PITS 484）→ mm2e（wleg 诚实
  重同步 = 证伪，PITS 485①：rest 移位 0.1-0.48-m 杀收敛）→ mm2f（旧
  wleg 回 + 西廊 10.5：5/7 破 + 2/7 对位 + 转向 clamp 1.2-rad 错向腿
  根 = PITS 486③）→ mm2g（6/7 破 + 4/7 对位 + **iron_ore drops =
  iron_ingot 规格矛盾** = PITS 486①）→ **用户裁 (c) 合并案**：场景
  v2.2 slot 5 预置 iron_ore 块（md5 1c0bcfe6）+ L5 手持 ingot 展示拍
  （不放置）+ 教学点「矿石变锭」并排 + 动态选槽（PITS 486②：pickup 恒
  落首空——L1-4 '2'/L6 '3'/L7 '3'）→ mm2h/mm2i（6/7：L7 '4' 选空索
  引静默门）→ **mm2j 全绿**。
- **终态（mm2j，13912-f 03:51）**：7/7 槽 material-exact（6 放置 + 1
  预置）+ 7/7 床破 + 墙 21 完好 + 平台零误破 + 零 stray + 零实体 +
  0 ERROR + iron_ingot 手持 + time 逐位 0.6364444444445723；save 三连
  A/B/C（6×）+ D（--demo-speed 1）+ probe = **五向 RAW 字节恒等 51451
  B**（6×≡1× 最强形）；空闲审计 463 张 0 同态段（户外日恒动；1 张
  f60 平帧 = Mesa 读回竞态 PITS 411⑥ 族排除）；3043/3043 + 构建零警
  告（零 C++ 内容相位）+ --list-demos 交叉检 OK（index 行手术格式保真
  单行）。
- **走位终定**：via 西廊 x10.0（墙余量 0.45-m）+ face_to 拆分预转
  （Δ>1.1-rad）+ 挖掘 stance zb+1.4（磁吸 1.03-m 域内 + 床列 flush 夹
  北漂）+ 瞄点 ON 床面 (xb+0.5, 54.5, zb+1.0)（t≈1 = 漂移 1×）+ z 末段
  0.5-m 收口 + 上墙 z 0.5-m 收口 + x 二段（中点 + 末 1-m）+ 上墙瞄点
  列中心 (xs+0.5, 55.3, −7.0)（槽面 cross 余量保上一槽 clip 净）+ RMB
  hold=3-f（边沿 1 次 + 抖动吸收）；绕行行 z−12.2（整 chunk 消微残差
  断言）。
- **开场/结尾定案（用户裁）**：aerial 升空砍（SURVIVAL 支结构性不可
  达——双击 Space 飞行硬面，PITS 485⑤；螺旋台阶留日后）；P0 环扫/走位
  全砍 = 静止 60-f 全貌（初始姿 yaw 0 = 床排 13-m 正面 + 墙 6.5-m 同
  框）；结尾 = 完工墙 close 80-f + C 135° 缓巡 + 近景 re-aim + 「收集
  成了」+ 5-s 静止尾 + 240-f 扩展。
- **交图**：opencode-sessions/materials_v2_preview/ 5 张（01 开场全貌
  f90 / 02 木破 f2520 / 03 铁展示 ingot f8310 / 04 上墙 glowstone
  f13020 / 05 完工墙近景 f13620）。
- **落树**：guide_materials.dmo 覆盖（62ea15d8 = timeline dmo）+
  scene v2.2（1c0bcfe6）+ index length 13912；fly_toggles 缺位（零飞
  行 = 无 patcher，格式纪律）；timeline 对（guide_materials_timeline.
  json/.dmo = 482800c6/62ea15d8）；PITS 483-486。

## ⑩ guide_river 重拍（门 250，12-05：场景参考范式——西半预挖 + 裸手东 7 格 + 夜窗 + bookend）

19841f（5:30，v3.37.0 16f 首版）→ **9635f（2:40，门 250）** →
**9217f（2:33，12-11 无效时间修剪批）**——用户 12-05 裁定
(b) + time 0.6 黄昏→夜 + **mobs pin**（rv1 门内捕获：夜窗 4 僵尸围攻
杀 demo 玩家 = config 域 hostile 生成 dmo 不可表达 → 新 C++ 面）：

- **场景 v2 = 完整参考**（gen_guide_river_v2.py → spec → mk_scene →
  .json.gz，md5 8e218390 幂等 ×2）：西半水沟 8 格预挖（x2..x9 y53 z-7
  → air）+ 营火 LIT (10,53,-7)（cross 非实体 = 踏过 + 水力凹口）+ 池
  4×4 十六源 1-deep 密封（x18..21 z-13..-10，v1 的 1-deep 律）+ dirt
  表层（裸手 0.75-s 挖掘面）+ SURVIVAL + P0 (1.5,54,-4.5) yaw -π/2
  pitch -0.25 朝东；v1→v2 字节手术（gen_river_v2_scene.py one-shot，
  恰好 11 面 diff 验证）+ **mk_scene 基线输入 .json.gz 漏改面修**
  （V3-18 漏改，PITS 487①）。
- **dmo `mobs` 严格 bool**（growth_speed/speed 先例逐字）：scene 形
  only、absent = 位级、present = 会话覆写（m_mobs + nether/end 双子
  三处，仅 spawn 门，零 format）+ MobsPinWorldSpec parse/拒收族/
  round-trip 单测——**本支 = 带 C++ 的内容相位**（3044/3044，+1）。
- **16 拍**（测量驱动：编译器生成全部瞄点/站位/走位，游戏当预言机
  --probe 逐拍 re-pin，不看像素）：P0 静止 1.5-s 全貌 → 入沟 → 沟底
  行走踏营火 → 裸手挖东 7 格 x11..x17（真时长 + 磁吸）→ 上东堤 →
  舀 1 (18,53,-13) → 倒水 W (2,53,-7)【营火熄灭 T0+22 律 verbatim】
  → 观西坡级联 8→1 → 舀 2 (18,53,-12) → 倒水 E (17,53,-7) → 观东坡
  8→2（V 形合拢）→ 火把 (14,54,-5) 水火对比 → **17-m 1-deep 趟水横
  渡**【脚 y54 = 水面 = 平台齐，走速 0.071-m/f 非游速——PITS 487③】
  → 第三人称双行巡视【北行 z-4.76 俯瞰全沟 / 南行 z-8.52 观池，东端
  21.26 = 平台缘 2.2-m margin PITS 418 族】→ **bookend：x1 干路直走
  回 P0**【x1 未挖 = 结构性干路不经沟】yaw -π/2 pitch -0.25 = 开场
  视点，5-s 静止尾 + finished dwell；11 提示全 471 字形表内。
- **终态钉**（rv15 + S2 双臂逐字）：沟水 [8,7,6,5,4,3,2,1,营火,
  2,3,4,5,6,7,8] 对称 V + 池 14 源 + 2 痕（x18 列）+ 火把 (14,54,-5)
  + 营火 ext + 玩家 P0 ±5cm (1.525,-4.545) yaw ≡ -π/2 + hp20 +
  dirt×7 + 空桶 + 实体 0 + fires [] + y54 零溢水 + time 0.8676。
- **门 250 全 PASS**：3044/3044（含 MobsPinWorldSpec）+ **五向 RAW
  字节恒等**（A/B/C 6× + D --demo-speed 1 + rv15 probe，vd24，214302
  B = 6×≡1× 最强形）+ **S2 双臂（vd80 默认 config = mobs pin E2E
  首考）**：save RAW EXACT（1635332 B）+ savenorm EXACT + 实体 0
  【config mobs ON × pin false】+ 截图 289/321 RAW + 32 = 读回相位
  竞态【PITS 411⑥ 扩展：N 捆绑 6× + vd80 下运动窗竞态 ~10%，
  B(9630)≡A(9570) 60-f 相位实例 = 仅太阳差，世界态零 diff 由 save
  权威】+ 空闲审计双臂 PASS（321 张 max interior 静帧 0f——户外太
  阳恒动）+ **canary 4 矩阵**：新 a==b RAW ×4 + 跨树（tm_river_old
  8adff8f）savenorm EXACT ×4 + 跨树 RAW EXACT ×4【mobs pin absent
  = 位级结构免疫】+ **S1 ≡ base20 247963 B ×2 RAW EXACT**【banner
  3.52.0 不变免重锚】+ 性能 A/B 同档【OW 900f：upd med
  0.703/0.737/0.743 vs 0.698/0.761/0.730 median 交错 + render
  0.86-0.97 同档 + swap 14.7-14.8 同档 + changesApplied 9/2/1 vs
  9/3/1 real-dt 域 + 跨树终档 savenorm EXACT】+ --list-demos 交叉检
  OK（9635f 02:40）。
- **门内捕获 PITS 487 九坑**：① mk_scene .json.gz 漏改面 ② 夜窗
  mobs → dmo mobs pin 新面 ③ 1-deep 沟水 = 走速非游速 ④ honest-
  track 轴翻转 = 180° 前转 + 反向推进【explicit-hold leg 后必 pin
  诚实重锚】⑤ canPlaceAt 自重叠静默拒收【torch rv13 库存不变零日
  志 = 门盲点】⑥ 顶面中心 aim = 站位无关【t≡1.0，格边距四向 0.5-m】
  ⑦ 边缘起步效率 53% ⑧ chunk GAP 边界损失 0.3-0.9-m/边界（不系
  统）⑨ probe config vd24 = 迭代面非正式门。
- **交图**：opencode-sessions/river_v2_preview/fullres/ 9 张（01 开场
  P0 黄昏全貌 f90 / 02 裸手挖 f660 / 03 西坡级联 f3450 / 04 舀 2
  f4980 / 05 东坡 V 形 f5610 / 06 火把水火 f6600 / 07 趟水 f7020 /
  08 巡视 f7710 / 09 bookend 终帧 f9630——六张目检实证）。
- **12-11 无效时间修剪（rv16→rv24，同批提交）**：用户实机「检查无效
  时间，有很多查看的时间」——观看静窗审计 ≈3750f = **62s（占 38%）**：
  重灾区 = 4 个 sweep 后站桩（观西/观东各 9s + 巡视 2×4s）+ 点击后长
  静窗（倒水 E 4s / 舀水×2 / 火把 2s）。裁法：4 个 sweep 保留（240f
  缓扫 = 镜头运动）+ sweep 后站桩 540f/240f→60f（s8/s11）/0f（s14）
  + 点击静窗 120→60f（舀×2/火把）/ 240→120f（倒水 E）/ 120→90f（倒水
  W）+ 开场 90f 全貌 / bookend 5s / finished dwell 保留（偏好②③）。
  终数 9217f = 2:33，观看静窗 62s→~36s（余 = 4 缓扫 16s + 开场 1.5s +
  bookend 5s + 点击确认 ≤1s ×7）。**门内捕获 PITS 488 三坑**（初裁
  rv16 探针全链脱轨）：① sweep 游标消耗漏计【240f 事件占游标，`f +=
  60` 使走位提前 130f 与扫视重叠 = yaw desync → 站位全漂，rv16-21 五
  轮 re-pin 永不收敛 = 结构性根】② dip 抽奖【1-m 沟槽行穿越 14f vs
  下落 15f 临界态，同 hold 三 regime 落点 -5.34/-6.48/-6.03】→ 结构解
  **slow-hop 过沟**【8f 最小跳 ×3 + 50f dwell，下蹲在 dwell 中完成】
  ③ 水池 dent 陷阱【x18.5 列过池角行 z-13/-12（level 7 痕水面 53.875
  < 平台 54）高速入水沉底 y53 卡 60f → s10 北腿走干列 x17.76 + 堤岸
  x18 列仅过 z-9 源满级行】。重验全绿：probe 4 流体事件 v1 精确
  （scoop (18,53,-13) / pourW (2,53,-7) / scoop2 (18,53,-12) / pourE
  (17,53,-7)）+ 沟 V 形逐位 [8,7,6,5,4,3,2,1,营火,2..8] + 池 14 源
  2 痕 + 火把 (14,54,-5) + 营火 extinguished + y54 零溢水 + 终位 P0
  ±0.19m (1.67,54,-4.58) + hp20 实体 0 + fires [] + **pacing 四向 RAW
  字节恒等**（A/B 6× + D --demo-speed 1 + probe，vd24）+ S2 双臂
  （vd80 默认 config = mobs pin E2E 再考）save RAW EXACT **1628657 B**
  + savenorm + 截图 287/307 RAW（20 = 运动窗读回相位竞态 PITS 411⑥
  族，save 权威）+ 空闲审计双臂 0 静帧 + --list-demos 交叉检 OK
  **9218f 02:33** + 交图刷新（rv24 帧 000090/000660/003360/004890/
  005640/006240/007050/007800/009210）。零 C++ / 零 format / banner
  3.52.0 不变 / 3044 不破。

## ⑪ guide_night 黑夜历险 v2（门 251，12-11：场景参考范式 + 全预置 + 短夜 150s + 场景 seed 采纳）

18301f（5:03，v3.38.0 16g 首版）→ **4800f（1:20）**——用户 12-11 定案
（全预置 + day_length 150s）+ 无效时间审计（timeline 无事件 gap >3s =
11532f = **192s，占 63%**：黎明静止 pad 57s + E 面板展示 25s + 站桩 20s +
sweep 静观 75s——v1 的 `g.sweep` = 单次瞬时 400-px 旋转 + 900-f 静观 =
平滑纪律违例的 legacy 形，重拍批门 242 的修复早于本支未覆盖）：

- **场景 v2 = v1 字节手术**（gen→mk_scene 全量构建否决：fires remaining
  real-dt 噪声 = 幂等破坏源，PITS 385 的场景资产面；**seed 重猎否决**：
  config seed 123456789 下首批 = zombie/cow/**skeleton**/zombie（帧绝对
  roll，P0/夜长不可改）→ 保留 seed 7 + **场景 seed 采纳 C++ 面**修用户
  面）：预置 bow (damage 0) h0 + arrow×4 h1 + torch×4 h2【用户「全预置」
  定案——house door/glass「直接初始就给」先例】+ table (38,54,-2)
  block+tables 双条目【journal 须 air→crafting_table 替换非追加——
  追加 = 「duplicate block edits」命名拒收门内捕获】+ fires×12 remaining
  3.0 钉 + **seed 7 保留 = spawn pin 逐位保真**（f60 sheep/f90 chicken/
  f120 chicken/f150 lone zombie (20.5,-17.5)——帧绝对 roll 与场景起始
  time / day_length 无关【夜窗 light gate 恒定实证：smoke 4/4 逐字】）+
  md5 a68d9680 幂等 ×2（pin 链 = gen spec → mk_scene → fires 钉 →
  gzip_pin → double-build byte compare）。
- **C++ 三面 + 一修（3047/3047，+3）**：① dmo world-spec `day_length`
  60..86400 strict（夜 18000f→4050f = 「活到天亮」的等待→结局；absent =
  位级；mobs pin 逐字先例 + DayCycle setDayLengthSeconds/dayLengthSeconds
  纯参数面）② **demo scene seed 采纳**（applyDemoArgs 场景分支 pre-read
  场景文件 seed——demoSceneSeed 纯 IO 面【gzip 魔数探测孪生】→
  m_config.set("world.seed") = net WELCOME-seed 单源先例 → buildScene 以
  场景 seed 生世界——**修 v1 场景 seed 7 vs 用户 config 123456789 =
  parseSave 硬检命名拒收的用户面 bug**【v1 门跑全用专用 config 未暴露】；
  其余 10 个 config-seed 场景 = no-op 带【跨树 canary EXACT = 结构免疫】）
  ③ hhmob probe 面（每 15-f mob 名+位置，combat re-pin feed——/tmp
  arrow_sim/aim_from_log 重启清空的 in-tree 重建，probe-gated 零 sim）
  + **day_length re-anchor 读序修**【先读 timeOfDay()（旧 scale）再改
  长度重锚——改后读 = 场景锚 180-s 按新 scale 读成 0.45 非 0.55 → 全夜
  时钟漂 900-f（终帧 t0.9834 夜未尽 vs 0.0834 日出）；用户 config
  day600 才触发、探针 config day150 侥幸正确 = TDD 双 config A/B
  捕获，PITS 489①】。
- **8 拍**（测量驱动 + probe 4 轮 nn1→nn4）：P0 静止 90-f 全貌【spawn
  pin 入画】→ kite E 19-m（zombie f150 追，gap 3.5-b/s 开 零伤）→
  **4 箭 full-draw combat**【v1 pin 全 miss 根 = v2 zombie 路径 = 追
  站点的直线（非 v1 的 kite 曲线），z 偏 3.3-m——night_aim 弹道求解器
  （水平 15-b/s 自眼 55.62 + drop 10t² + AABB 盒检）从 hhmob 轨迹重解
  3.78-m/1.59-m×3 → **kill f1775 = 安全窗 f1741-1859**（post-kill tick
  f1800 = 帧绝对 roll 预测 sheep = 实测逐字；f1890/2130 skeleton 危险
  tick 避开——roll 预测器 Python 镜像验证 4/4）】→ SE 11.5-m → **火把
  环 ×4**【顶面中心 aim y54.0——y53.5 = 1-cm 格边界抽奖 4 把全 z+1 行
  捕获，PITS 489④】→ sweep 240-f ×1（夜火把全景，v1 5×900-f 的裁）→
  **bookend 回 P0**（19.68,-12.82 = P0±0.26-m）+ 地平线 pitch -0.035
  【face_gradual 只转 yaw 的终帧盯地捕获】+ 日出 t0.0834 静止帧；5 提示
  全 471 字形表内（夜晚来了/怪物来了/射箭/火把照亮黑夜/活到天亮——
  看/跑/短/程/武/站/住/守/日 全缺 = 措辞规避）+ 末提示 = 活到天亮
  【m_demoHint 持有至下一提示——缺失则终帧继承火把行，交图目检捕获；
  提示 = 零 sim 面实证：加提示后 S2C2 save ≡ S2D 字节恒等】。
- **终态钉**（pacing 四向逐字）：火把 (26/19/13,-13)+(19,-19) 精确 /
  player P0±0.26-m yaw -π/2 pitch -0.035 / **hp 20**（zombie 1.6-m 处
  先死 = 近战零）/ bow dmg 4 + **rotten_flesh ×1（磁吸入库存 = 教学
  点：怪掉东西）**/ arrow 0 / entities 0 / time 0.0834（dawn ramp 进行
  中 = 日出可见）。
- **门 251 全 PASS**：3047/3047（+3：DayLengthWorldSpec /
  DemoSceneSeedPeek / SetDayLengthPreservesAnchor）+ **pacing 四向 RAW
  字节恒等**（A/B 6× + D --demo-speed 1 + probe，vd24）+ S2 双臂用户
  默认 config（vd80/day600/seed123456789 = **seed 采纳 + day_length
  pin 双 E2E**：「123456789 -> 7」+「150 s」日志行 + save RAW EXACT
  + save RAW EXACT **1182629 B** + savenorm + 截图 128/160 RAW（32 =
  运动窗读回相位竞态 PITS 411⑥ 族，save 权威）+ 空闲审计 0 静帧）+
  canary 4 跨树（tm_night_old 6a35889）树内 + 跨树 RAW/savenorm EXACT ×4
  【day_length absent + 采纳 no-op + hhmob probe-gated = 结构免疫】+ S1
  重锚 **249765 B @f180** ×2 RAW
  EXACT【用户 ui.scale 2.0 时代——247963 锚 = ui 变更前面，PITS 426②
  菜单期重锚先例；f60 warp 竞态 → f180 + warp 验证纪律】+
  --list-demos 交叉检 OK 4801f 01:20 + 交图 9 张。
- **门内捕获 PITS 489 六坑**：① re-anchor 读序 ② 场景 seed 用户面拒收
  + 采纳面 ③ DSL 返回值形族（at/click/sweep_gradual 返回 self；
  look_point/face_gradual/walk_leg 返回 landed——四连捕获）④ 火把顶面
  中心 aim ⑤ kill 帧安全窗（帧绝对 roll 预测）⑥ hhmob in-tree + sweep
  legacy 形。

## ⑫ 维度远征章规划（12-12 用户裁：4 支 + ④ 真实弓战）

用户 12-12 反馈：dimension 章现有 2 支「主题不够明确，内容也不够准确」→
重新规划。**定案 4 支**（叙事链：去下界 → 得合金 → 入末地 → 打龙），
每支单一主题；④ = **A 真实弓战**（先破 6 晶 + 弓射 200 HP 到 0，不做
--dragon-damage 秒杀）。诊断：

- **现 guide_nether（3:01）**：主题漂成「传送」——点火→传送→环视，
  「为什么去下界」零内容（招牌 netherite 链 V3-4 全 11 支 demo 零演示）；
  且 v1 用 legacy 瞬时 sweep（1000-1200 px 一帧跳）+ 下界 2400-f 静帧
  （无太阳 = 字节恒等静帧，空闲审计必挂）+ 无 hint + 无 speed（1× 慢放）。
- **现 guide_dragon（4:13）**：三处不准——① 龙 --dragon-damage 200 同帧
  秒死无战斗 ② 破晶在龙死后（真实序 = 先破晶断疗再打，水晶 = 治疗源）
  ③ 珍珠 28° 40-m 孤掷无教学语境。

**已验证事实**（规划准确性根基）：

| 事实 | 值 |
|---|---|
| scene 维度开局 | `applySave` 采纳 `playerDimension`；`netherNeeded`/`endNeeded` 含 `playerDimension=="nether"/"end"` → `ensureNether/End()` 构造 + `setWorld` 换绑 + 3×3 catch-up 盘（传送 twin）= **零新 C++** |
| netherite 链 | debris（hardness 10，drops 自身，smeltable_to scrap）→ 熔 10 s/件 → **4 scrap + 4 gold = 1 锭**（shapeless）→ **1 锭 + 1 钻石胸甲 = netherite 胸甲**（shapeless 升级，非 4 锭）；镐 = 3 锭 + 2 棍（12 debris，demo 太长否决） |
| 弓 | shoot_damage 5.0 / shoot_speed 15（平射 11.25 m）→ 龙 200 HP = **40 箭** |
| 6 水晶 | 2 出口晶 (±2,54,0) 近处手破（hardness 0 瞬破）；4 塔晶 (±50,**59**,±50) 在**实心 5×5 黑曜石柱**（y53-58，不可爬）顶 = 柱脚 ~73-80° 大仰角射箭（shatter_on_arrow） |
| 龙飞行 | **orbit = 固定圆心 r30 恒角速 ω=0.233 rad/s**（弧速 = speed 0.7 × kDragonOrbitSpeedScale 10）/ strafe 横漂 3.5 b/s 3.5 s + 火球 2.5 s 冷却 / perch 出口锚静止（咆哮 1.25 s → 吐息 3 s × 4 连或受击 >50 起飞）= **解析可预测，预测器比夜 zombie 简单** |
| 龙自刷 | `playerInEnd ∧ mobs ∧ 无龙 ∧ 无蛋 → 60 f → (0.5,58,0.5)` = ④ scene 开局末地 + mobs ON 免费确定性刷 boss |
| 煤 | fuel_time 80 s（8 熔/枚）→ ② 预置 1 枚煤够 4 熔 |
| 存档 furnace 段 | `furnaces: [{pos, state: {input, fuel, output, progress_substeps, fuel_substeps}}]`（strict 字段集 + journal 块交叉检） |
| hint 字形 | 471 表实测：古/残/碎/钻/胸/升/穿/装/好/去/礼/防/海/玄/更/很 全缺；安全词 = 黑矿石/熔炼/合金/合金甲/末地的甲/点火传送门/传送门亮了/走进传送门/来到下界/下界之旅 |

**四支详案**：

- **① 下界传送门（门 253，~2 min）**：主题 = 纯传送机制。scene 沿用现
  guide_nether（overworld 平台 + 14 格黑曜石框 + flint h0，view_distance 8
  已钉）。v2 拍 = P0 90 f 静止全貌（hint 点火传送门）→ look_point 渐变瞄
  底行顶面 (5.5,55,-3.5) → RMB 2 f tap 点火（hint 传送门亮了）→ 短缓扫
  120 f → walk_leg 入框 (5.5,-3.5)（hint 走进传送门）→ 150 f 传送（8:1 落
  生成框底中心 (1,55,-0.5) 重锚）→ 走 +z 4 m 下 frame（2 m 落无坠伤 →
  (1,53,3.5) 重锚）→ 下界巡视（走环 E/S + sweep_gradual 240 f ×3：玄武岩
  柱/熔岩海/红天/生成返程门——全缓扫，砍 v1 的 1000-f 瞬时跳扫与 2400-f
  静帧）→ bookend 回落点 + 90 f 静止（hint 下界之旅）；speed 6 + view_
  distance 8 + sim 3。**演示固定第三人称 2.5 m**（v1 的 C tap 已 no-op，
  移除）。
- **② 下界合金（门 254，~3-4 min）·新支**：主题 = netherite 材料链（V3-4
  招牌零 demo 覆盖）。**scene 开局在下界**（`player.dimension=nether`，
  首个非 overworld scene = 本批第一道门：最小 scene 探针实证）。预置 =
  下界世界生成台地（种子 123456789 派生，probe 选点：平坦台地 + 玄武岩
  柱/熔岩海入画）+ ancient_debris 露头 4 格（表面 depth-0，materials
  范式）+ 熔炉（state 预置 1 煤 fuel，input/output 空）+ h0 钻石镐 + h1
  金锭×4（下界金，prepared-start 记档）+ h2 钻石胸甲。**mobs pin
  false**（聚焦资源环，避 ghast 火球；熔岩海+玄武岩+红天氛围足够）。拍
  = P0 90 f（hint 黑矿石在下界）→ 挖 4 debris（真时长，hint 挖黑矿石）→
  磁吸 → 熔炉 4 循环（开炉→放 debris slot 120→看火/进度→收 slot 122，
  hint 熔炼黑矿石）→ E 2×2 合成锭（4 scrap + 4 gold，hint 矿石是合金之
  源）→ 合成胸甲（1 锭 + 1 钻石胸甲，hint 合成合金）→ RMB 穿上（hint
  合金甲）→ bookend 回 P0 第三人称（hint 末地的甲 = 章节闭环：下界备战
  → 末地讨龙）。
- **③ 末地传送门（门 255，~3 min，后续批）**：主题 = 嵌眼 + 1:1 传送 +
  珍珠当传送工具。scene = 现 guide_dragon 的 overworld 段（12 格 frame
  环 + 12 eye + 1 pearl + netherite 甲 4）。拍 = 嵌 12 眼（GOOD cell
  末位）→ 传送 (40,53,0) → 末地地貌巡视（虚空/岛群/chorus/出口门/塔
  晶）→ 珍珠 28° 40-m 掷入竞技场（珍珠教学归此支，不再是 ④ 的孤掷）→
  bookend。**mobs pin false**（tour 不要龙/末影人）。
- **④ 末影龙（门 256，~5-6 min，后续批）·A 真实弓战**：主题 = 先断疗再
  讨龙。scene 开局在末地（竞技场 worldgen 自带 4 塔 + 6 晶 + 出口门），
  预置 netherite 甲 4 + 弓 + 箭×40+，**mobs ON**（龙 f60 自刷 + wail）。
  拍 = P0（天上盘旋的龙）→ 龙 f60 自刷 → **破 2 出口晶（手破瞬破）→
  4 塔晶（柱脚 ~73-80° 仰角射箭）** → **弓战 40 箭**（战术 = 轨道圆伏
  击：玩家站 r30 轨道径上，龙恒角速掠过 11.25-m 窗即放箭；perch 时玩家
  >20-m 避吐息【吐息云落玩家脚位 20-m 内才中，退开 = miss】）→ 0 HP →
  蛋 (0,54,0) + 23 orb（200 XP）+ 升天 → 出口门返程（900 f 冷却）→
  bookend overworld。**全章最重 authoring**：需龙飞行预测器（orbit 解析
  圆 + strafe/perch 状态机，night_aim 范式）+ `hhdragon` 探针面（hhmob
  孪生，每 N 帧报龙位/状态）。风险 = 4 塔晶仰角 pin + 40 箭逐箭 pin +
  玩家承伤管理（火球甲减 6→1.2；吐息 3 HP/s 效果不走甲减 = 走位规
  避）。

**章节使能**：①-④ 全部**零新 sim 面 / 零 format / sim 3 不 bump /
banner 3.53.0 不 bump**（纯内容相位，复用 scene 维度开局 + mobs pin +
day_length + view_distance pin + 珍珠 + 末地传送门 + 龙 boss + netherite
纯数据链）。② 收尾默认 = **netherite 胸甲**（4 debris，喂 ④）；金默认 =
**预置 4 金锭**（prepared-start 记档）；④ 破晶默认 = **全 6 晶**。

### ⑫① guide_nether 重拍（门 253）

10865f（3:01，16h① 首版）→ **2817f（0:46）**。v1 三缺陷（recon 用户
config mobs-on 跑实证）：① **内容事故** = 无 mobs pin，用户 config
（mobs on）下 hoglin f150 入镜 → **f3300 把 demo 玩家打死**（「被
hoglin 杀死」，70% 尾段 = 死亡屏冻结）——门跑用 mobs-off 专用 config
掩盖（PITS 489② 场景 seed 用户面拒收的孪生坑：门专用 config 掩用户
面）② legacy 瞬时 sweep（1000-1200 px 一帧跳）+ 下界 2400-f 静帧
（无太阳 = 字节恒等静帧）③ 无 hint / 无 speed（1× 慢放）。
**灵魂沙坑**（recon 走速反解 0.13 b/s 起步误判 → 30-f 分辨率 1.14 b/s
= 0.4× 实证）：落点区 biome = soul_sand_valley（表面 y52 灵魂沙）→
4.3 校准的 walk 模型每腿 2.5× 高估 → **v1 的「walk loop」实际 =
4×3-m 小圈**（v1 终 z2.87 = 漂移相消不可见）——场景表层手术
（y52 → netherrack，x[-2..11] z[-4..14]，266 格 journal；diff-journal
自动剔 37 个 no-op 格 = 存档纪律正确）。v2 = P0 90f（hint 点火传送
门）→ look_point 渐变瞄底行顶面 + RMB 点火（hint 传送门亮了）→
180f 缓扫 → 入框 + 150f 传送（pin 沿用 v1：aim (5.5,55,-3.5) /
落 (1,55,-0.5) / yaw KEPT 0.0）→ 下 frame（2-m 落无坠伤）→ 下界巡
视（7-m 环 ×4 + 300f 缓扫 ×4：玄武岩柱/红天/返程门）→ bookend 返
程门正脸 90f（hint 下界之旅）；speed 6 + view_distance 8 + mobs
false + sim 3。终态 = nether (0.931,53,3.719) hp20 + flint dmg 1
（点火真实消耗）+ 实体 0。**门 253 全 PASS**：3048/3048（零 C++ 内容
相位沿用）+ author ×2 字节恒等 + S2 双臂用户 config（save RAW EXACT
**3937 B** + savenorm + 截图 92/93 RAW【1 = Mesa 无头读回相位竞态
PITS 411⑥ 族，save 权威】+ 空闲审计 0 静帧）+ pacing 四向 RAW 字节
恒等（A/B 6× + D --demo-speed 1 + P --probe，全用户 config）+ canary
4 跨树（tm_dim_old bc60ef5）树内 + 跨树 RAW/savenorm EXACT ×4 + S1
【菜单 f180 ×2 RAW EXACT **249750 B** = v3.53.0 锚 + 游戏 f60 无输入
跨树 RAW EXACT】+ --list-demos 交叉检 OK 2817f 00:46 + 交图 8 帧。
PITS 491 三坑。

### ⑫② guide_netherite（门 254）·新支

**0:00 → 6358f（1:45）** = netherite 材料链（V3-4 招牌，11 支零覆盖）。
**设计 = 真实 MC 流**（probe 双坑倒逼）：① **D9 容器态 overworld-
only**（game_interaction.cpp setBlock 单收口 `if (!nether && !end)`：
下界熔炉块可放置但态永不注册 = 面板开不了，nt_p5 实证）→ 熔炼移到
overworld 基地，返程成 demo 内容（教「怎么回来」）② **bootstrap 死
锁**（iron 镐 vs debris = 错误工具 ×0.1 = **37.5-s/格**，快工具 =
netherite 镐 = 产品自身）→ 场景 = 已挖参考（4 矿洞 + 4 矿石 item
预置，16b 范式）。scene（首个非 overworld scene，applySave
playerDimension 采纳 + ensureNether 构造 + setWorld 换绑实证）= v1
下界 scene 基底 + 五面手术：overworld 框点亮（6 内部格 air→
nether_portal + states，PITS 383① 双条目纪律）+ 基地熔炉（9,54,0）
预点燃料（fuel_substeps 4800 = 80-s）+ nether 表层 patch（x[-2..18]
——nt_p10 捕获返程路 x<10 仍是灵魂沙 = 走位脱轨）+ 4 矿洞 + 预置
返程门（26 块 + 6 states = ⑫① travel 生成框逐字）+ 玩家 nether
开局 (13.5,53,7.5)。demo = P0（4 矿洞参考，hint 黑矿石在下界）→ 返
程（走入预置门 → 8:1 逆映射落 overworld 框内 **(6.35,55,-3.5)**【南
出框——东走撞框 x7 柱 nt_p10 捕获】，hint 回到主世界）→ 基地 4 熔
（开炉→放 debris→缓扫 fill×4【炉火粒子 + 太阳恒动 = 0 静帧】，
「Furnace smelt complete: netherite_scrap」×4 逐字）→ 收 scrap×4 →
E 2×2 合成锭（4 scrap g0 + 4 gold g1 = 整堆 left-click 放，shapeless
单拍）→ 合成胸甲（1 锭 + 1 钻石胸甲）→ **RMB 穿上**（终 armor
netherite_chestplate）→ bookend（框前，hint 末地的甲 = 章节闭环：
下界备战 → 末地讨龙）。mobs pin false（probe 捕获：mobs on 时 nether
mob 站进瞄准线 = LMB 全变攻击【targetMobFor 命中 = resetBreaking +
挥击】，挖掘 18-s 零进度）。**门 254 全 PASS**：3048/3048 沿用 +
author ×2 字节恒等 + 场景手术幂等 ×2（md5 41d382cb，nether journal
425 格）+ **nether 开局 scene 探针**（ensureNether 构造 + setWorld
换绑 + 玩家 (13.5,53,7.5) 实证 = 首个非 overworld scene）+ S2 双臂用
户 config（save RAW EXACT **4467 B** + savenorm + 截图 211/211 RAW +
空闲审计 0 静帧）+ pacing 四向 RAW 字节恒等（A/B 6× + D --demo-
speed 1 + P --probe）+ canary 4 跨树 EXACT ×4（与 ⑫① 共跑——canary
4 = fresh 世界无输入，两 commit 对 canary 资产零触碰）+ S1 同 ⑫① +
--list-demos 交叉检 OK 6358f 01:45 + 交图 8 帧 + 终态 overworld
(7.08,54,-1.48) hp20 + **armor netherite_chestplate** + inv 仅 h0
iron_pickaxe（全链消耗干净）+ 炉残态（fuel 空 / fuel_substeps 3845
= 预点 80-s 余火）+ 实体 0。PITS 492 五坑。

### ⑫① v3 guide_nether 手建传送门重拍（门 255，12-13）

12-13 用户实机复验报「**下界传送门的搭建没体现出来**」（v2 2817f 0:46
场景预置 14 格黑曜石环，demo 仅点火+传送+巡视）。v3 = demo 亲手搭整框：
10865f → 2817f → **6748f（1:52 @1× sim 时；speed 6 回放 ~21s 墙钟）**，
banner 3.53.0 不变（纯内容相位）。

**物理根（无脚手架不可建的证明，设计期 DDA 全枚举 + pn1 实证双定案）**：
顶面命中（柱体堆叠唯一面）须**眼高于面平面**（射线自面上方入支撑顶面；
1 宽柱的侧面链被生长中的柱自截——地面眼 55.62 瞄 (4,56) 顶面必中
(4,55) 的 +Z/+X 面 → stray 邻格，house「中链 +X 面」范式的失败镜像）；
引擎跳（v0 8.5 b/s、g 32、entity.cpp 注释 ~1.125m 类，pn1 实测顶点升
**1.2m**）自 1 高底行台（feet 55、眼 56.62、峰 57.75-57.82）距 y58
封顶面差 **0.18-0.25m**；2 高台（feet 56、峰眼 **58.82**）过 0.82 裕量
⇒ 4×5 帧（core scanPortalFrames 最小帧，不可缩小）的封顶 4 格
(4,58)(7,58)(5,58)(6,58) **无 2 高台结构性不可建**。定案 = **场景预置 4
泥土 2 高脚手架**（(3,54/55,−4)+(8,54/55,−4)，scene 参考范式 =
materials/river v2 先例）+ demo 结尾**裸手挖回**（0.75s/格 = 教学挖掘面）
→ 终世界 = 干净 14 格帧（journal 净 +14 obsidian，脚手架净零）。

**场景 v3**（`tools/scenes/patch_guide_nether_v3_scene.py`，gzip_pin 幂等
×2，md5 **d4486e32**，2692 B）= v2 −14 obsidian 环 + 库存 h1
obsidian×14（selected 0 = h0 flint 不动）+ 4 泥土高台；其余逐字节
（seed 123456789 / time 0.25 / SURVIVAL / 12×11 平台 / 玩家
(5.5,54,−2.0) yaw 0 pitch −0.1 / nether 266 格表层 patch）。

**拍序 17 段（测量驱动建造范式：编译器生成全部瞄点/站位/走位，游戏当
预言机，零手写坐实；pin 全出 pn1-pn6 + micro）**：

| 段 | f | 内容 | 站位/关键 pin |
|---|---|---|---|
| s1 | 31 | P0 静止 90f，hint「建造传送门」f30 | (5.50,−2.00) |
| s2 | 96 | select 2（h1 obsidian，1-based） | (5.50,−2.00) |
| s3 | 589 | 底行 4：(5)(6)(4,54) 出生点 ±1 对角 + 走 (7.5,−2.0) 直南 (7,54)【493①】 | (7.55,−2.00) |
| s4 | 701 | 左高台爬：(4,54)顶 feet55（头格 air 窗）→ 平台顶 feet56，reanchor | (3.68,−3.24) |
| s5 | 1051 | 左柱 (4,55)(4,56)(4,57) 站瞄（眼 57.62，margin 2.62/1.62/0.62）+ **(4,58) 跳放 apex**（pre-look pitch-only 9f < 16f 窗，493③） | (3.63,−3.24) |
| s6 | 1109 | 左 2m 落（无坠伤），reanchor（漂移 +0.8m，493②） | (3.68,−1.85) |
| s7 | 1388 | 右爬：直南 (7.5,−2.0) + **hold=35 长持 step-up 腿**（493② micro 形）+ x-leg 平台顶，reanchor | (8.45,−3.78) |
| s8 | 1846 | **(5,58) 右跳长射线 3.5m 先**（(4,58) +X 面，(7,58)(6,58) air 列过顶——序先于 (7,58) 否则角截）+ (7,55)(7,56)(7,57) 站瞄 + (7,58) 跳放 apex | (8.50,−3.78) |
| s9 | 1912 | 右 2m 落，reanchor | (8.45,−1.49) |
| s10 | 2215 | (6,58) 地面陡瞄（(5,58) +X 面，pitch 1.20 < 1.5 钳，stance (6.5,−2.5)，493④） | (6.45,−2.56) |
| s11 | 2528 | 门已建成：sweep 180f 0.9 + 回转 | (6.45,−2.56) |
| s12 | 3656 | 收回高台：直南列站位挖 4（493⑤a/b）+ 150f 磁吸驻留（493⑦） | (8.52,−2.56) |
| s13 | 4307 | **回出生点站位点火**（493⑤c razor 裁决）+「传送门亮了」+ sweep 180f | (5.46,−2.56) |
| s14 | 4569 | 走进传送门（v2 pin 逐字：step-up 底行 + 150f 窗）→ 落 (1,55,−0.5) reanchor +「来到下界」 | (1.00,−0.55) |
| s15 | 4684 | 下界 step-off（v2 逐字） | (1.00,3.52) |
| s16 | 6307 | 下界巡视 4×300f 缓扫（v2 逐字：玄武岩柱/熔岩海/返程门/红天） | (0.93,3.48) |
| s17 | 6747 | bookend 返程门正脸 90f +「下界之旅」（v2 逐字） | (0.93,3.43) |

**hint 8 条（字形权威 = replay init fail-fast，author 侧 471 表 twin）**：
建造传送门 → 先上高台 → 门已建成 → 收回高台 → 传送门亮了 / 走进传送门 /
来到下界 / 下界之旅（v2 五条原样）——12-13 主会话核证定案措辞
（搭 U+642D/框 U+6846/曜 U+66DC/脚 U+811A/架 U+67B6/跳 U+8DF3/拆
U+62C6/站 U+7AD9 全缺；先上高台/收回高台 全码点在可用池且运行实证）。

**门 255 全 PASS**：probe pn1→pn6 五轮（pn5/pn6 = 0 place-rejected +
14/14 + Portal activated + Traveled + finished；门内捕获全入 PITS
493①-⑦ + micro 对照实验 1 形）+ **S2 双臂用户 config**（save RAW
**A==B EXACT 4164 B**，706 block edits / 18 fluid / 0 entities；主会话
独立重跑 + 子 agent 档交叉 RAW EXACT）+ **pacing 四向 RAW 字节恒等**
（A/B 6× + D --demo-speed 1 + P --probe）+ 空闲审计 224 张 30f **0
静帧**（主会话独立复算：零同态对）+ author ×2 字节恒等 + **canary 4
跨树全 EXACT + S1 双锚（title 249750 B ×2 + game f60 跨树 EXACT）=
零字体/零 C++ 门面延续**（主会话复核）+ --list-demos 交叉检 OK 6748f
01:52（index re-pin 2817→6748 单行，PITS 464 格式保真）+ 交图 7 帧
（f000060 P0 带 hint【493⑥】/ f001050 左柱中期 / f002220 (6,58) 封顶 /
f003660 门已建成 / f004320 点火 / f005400 下界巡视 / f006720 bookend）。

**v2→v3 存档 journal 对拍（n2a vs vn3_s2a，主会话）**：636 → 706 block
edits = 636 + 70 + 0 + 0——+70 air 条目全在 y35 自然熔岩袋区（x20..31,
z−3..24，**demo 域外**）= 既有 feature 的 real-dt 沉降域（v2 47s 存档
捕获瞬态：fire (30,35,25) remaining 2.87s + 70 格带值；v3 112s 捕获终态：
fire→air ×1 + air ×70——PITS 385 fires-real-dt 族；袋 obsidian 6 格
(26..30,35,29)+(31,35,28) **v2/v3 逐字节相同 = 非 v3 引入**）；帧 14 格
v2 场景预置 = v3 手建**逐格恒等**（14 格集合两档相同 = 手建最强形）；
脚手架 4 泥土 = v3 场景预置 → demo 挖回 → 终态净零（两档终态均无）；
nether 段 255 edits / states 6 / nether_entities 0 两档逐字；fluid
17→18（+1 同袋域）。**零 C++ / 零 format / sim 3 不 bump / banner
3.53.0 不变**（纯内容相位，canary 跨树 EXACT 结构免疫）。

## ⑫④ 前置：末地天空紫色黎明（12-14 用户实机诉求，主会话）

用户 12-14 复验维度章报两条 ④ 前置诉求：①「末地的天空太暗了，看不清楚龙。
不过也不能太亮，早上的天空可以是紫色」②「末影龙太小了，很简陋，照 MC 末影龙
图片做」。① = 本节前置提交（渲染面，End-scoped）：

- **kEndSkyColor 0.05/0.03/0.06 → 0.30/0.22/0.45**（game_render.cpp 具名常量
  族，雾色同源自动跟 = u_fogColor 读 sky）+ **kAmbientEnd 0.25 → 0.45**
  （game.hpp，u_ambient/u_caveAmbient 双 floor 单源）——紫色黎明定案 = 夜紫
  与主世界白天蓝之间（用户「不能太亮」），龙 = 深色剪影对亮紫天的 MC 读法。
- **门臂（主会话独立执行）**：3048/3048（-Werror 0）+ guide_end 存档跨二进制
  RAW EXACT（旧 bc60ef5 == 新，sim 位级）+ guide_end 截图面：末地段 f1980-
  f5010 紫色黎明生效（98.5% 像素，新二进制 ×3 跑帧锁定字节稳定）+ overworld
  段 61/62 帧字节恒等 + **f1800 单帧截图竞态 = 既有 Mesa 无头读回族**（旧
  二进制 X/Y 对 f60/f4770 同款竞态实证，PITS 411⑥ 扩展面——位级权威 = save
  RAW，截图臂 = 单跑内视觉面）+ guide_nether ①v3 存档跨二进制 EXACT（下界
  面位级）+ canary 4 跨树 in-tree/cross-tree RAW EXACT ×4 + S1 双锚（title
  249750 B ×2 == 门 256 锚【全景资产未动】+ game f60 跨树 RAW EXACT）。
- ② = 龙模型 MC 式重做（下一提交，规格 = 1.8.9 ModelDragon 源码核证：翼展
  15.5 块 = MC hitbox 16 精确 / 身 1.5×1.5×4 / 颈 5 节 + 头 1³ + 颚 / 尾
  12 节渐细 / 4 腿三段 / 双段翼折叠扇动 0.2+0.75 rad）。

### ⑫③ guide_end 末地传送门（门 256，12-13/14）·新支

**0:00 → 5733f（1:35）** = 维度章第三支：末地传送门的「搭建」体现（嵌 12 末影眼
激活）+ 进末地 38-m 步行 tour + 出口传送门返程（与 ⑫① v3 手搭黑曜石框对仗：
① = 放块，③ = 嵌眼）。场景 = guide_dragon v1 字节手术
（`tools/scenes/patch_guide_end_scene.py`，gzip_pin 幂等 ×2，md5 **48682fc6**，
1954 B：库存 h1-h5 清空只留 h0 ender_eye×12，平台/环 12 格/出生位/time 0.25/
seed 123456789 逐字节不变）+ 世界规格 speed 6 / view_distance 8 / **mobs false**
（末地 = 纯净台地 + 虚空 + 出口门，无末影人无龙）。

**拍序 8 段（测量驱动，pin 全出 ve_p1-p5）**：

| 段 | f | 内容 | 关键 pin |
|---|---|---|---|
| s1 | 0 | P0 静止 + 转台（v1 逐字）+ hint「末地传送门」f30 | (2.5,2.5) |
| s2 | 240 | 嵌 12 眼（**v1 段逐字复用**：select 1 + w-hold 绕行 + 12 RMB 54-f 节奏 + GOOD cell (6,4) 末位 PITS 421）+ hint「把末影放入环中」 | 激活 f1088 `End portal activated at (6, 54, 6)` |
| s3 | 1092 | step-out 跨 z4 框行 + 170° 300-f 电影 pan + hint「末地传送门亮了」+ 180-f 扫 + 回转 | rest (6.42,2.67)；出框静默取消倒计时（portalEntryStep 源码证） |
| s4 | 1831 | hint「走进末地传送门」+ step-in 3.33-m 腿落中心 + 150-f 窗 → **travel f1980 = 装弹+60 逐帧** | `Traveled to end at (40, 53, 0) from (6, 54, 6)`；re-anchor (40.5,53,0.5) yaw +π/2 |
| s5 | 2113 | 末地 38-m 步行 tour（19 腿 2-m 分块西行 + 4 缓扫：台地全貌/出口远观/中途/出口近观同框水晶） | 走速 4.3 b/s 实证（end_plains 无速度因子）；rests A/B/D/C 全 probe 实测 |
| s6 | 4914 | hint「出口传送门返回」+ 3.3-m 跨框腿（踩 (2,53,1) **无火行** PITS 494①、穿非实 portal、落中心）+ 150-f 窗 → **return f5025** | `Traveled to overworld (end exit) at (0, 54, 0) from (0, 53, 1)`（v1 同形 from-cell） |
| s7 | 5153 | 135° 1.5-s 缓转 + 点门 + hint「回到主世界」 | 落 (0.5,54,0.5) = spawnPoint（无床回落源码证） |
| s8 | 5282 | hint「末地之旅」+ sweep 240-f + 回转 + 90-f 静止（日出） | 终姿 (0.5,54,0.5) |

**hint 8 条**（主会话核证措辞池，缺字族规避）：末地传送门 / 把末影放入环中 /
末地传送门亮了 / 走进末地传送门 / 来到末地 / 出口传送门返回 / 回到主世界 /
末地之旅。

**终态 pin（ve_a 存档 3138 B，四方 pacing 逐字节同）**：overworld (0.5,54,0.5)
yaw 3.926908 pitch −0.131232 / hp 20 / hunger 18 / 库存 36 槽全空（12 眼耗净）/
ow journal 656 = **eyed 12 精确集 + portal 9 精确集** + 平台 + y34/35 熔岩袋域
82 格【10-f 零输入 control 实证同剥 40 no-op 格 = sim-3 世界生成基线面，demo
零贡献——guide_nether ⑫① 同款既有 feature】/ end journal 31 = 入场平台 25
obsidian + 6 晶火（D9）/ entities 双维 0 / time 0.4092499999999931。

**门 256 全 PASS**：probe ve_p1→ve_p5 五轮（ve_p1 死亡二分 bis×14 定案晶火区；
ve_p5 pin 收敛复现 ±0.0002）+ S2 双臂用户 config（save RAW **A==B EXACT 3138 B**
+ savenorm + 截图 191/191 RAW EXACT，主会话独立重跑复核）+ pacing 四向 RAW
字节恒等（A/B 6× + D --demo-speed 1 + P --probe，3138 B ×4）+ 空闲审计 191×2 张
零同态对（主会话独立复算）+ author ×2 字节恒等 + canary 4 跨树（tm_dim_old
bc60ef5）RAW/savenorm EXACT ×4 + S1 双锚（title 249750 B ×2 + game f60 跨树
RAW EXACT = 零字体/零 C++ 门面延续）+ --list-demos 交叉检 OK 5733f 01:35
（index dimension 章 3→4 条，guide_dragon seq 3→4）+ 交图 8 帧（shotsB 30-f
栅格）。**零 C++ / 零 format / sim 3 不 bump / banner 3.53.0**（纯内容相位）；
PITS 494 三坑。

### ⑫④ guide_dragon v2 末影龙真弓战 + 44 盒 MC 模型（门 257，12-14）

15214f 04:13（v1 = `--dragon-damage 200` 同帧杀仪式）→ **40755f 11:19 真弓战**
（用户 12-12 裁 A 真实弓战：先破 6 晶 + 弓射 200 HP 到 0）。

**物理根定案**：200 HP ÷ 4.948 箭伤（bow 5.0 名义 × power 0.9896 实测）= 40.4
→ **41 箭**；起飞门 perchDamage > 50 strict（11 箭 = 54.4 ✓ / 10 = 49.5 ✗）=
**4-perch 轮 11+11+11+8**；晶回血 1/30f（不先破 6 晶 = 回血追平伤害死循环）+
perch 概率 1/(3+晶) = **先破 6 晶**（出口 2 LMB 裸手 f1839/f2036【r3 爆 = 25
y52 爆坑 fill 根】+ 塔 4 箭仰射 f3913/f5735/f7326/f9148）；1 箭/480-f 周期
（2 箭周期结构不可行：往返 492-f > perch 窗）；**RET (17.5,0.5) distH 16.6 >
detect_radius 16 = 0 growl/0 cloud 结构性**（战斗站位 = 龙感知外，hp 20 恒
定的根）；STANCE (5.5,0.5) Rh 5.0 箭窗 33–86°（pitch 65°，飞行 ~11-f）；A+90
锚（in-walk 起于 check A+75 后 15-f 吸收 ±15-f 到达误差）。

**场景 v2 手术面**（md5 **29c40e36**，3882 B，幂等 ×2，end journal 628）：
点亮门 21 格零 states【12 end_portal_frame_eyed + 9 end_portal 中心 3×3，块
形态即点亮形态，rescan 环完整 = PITS 495㉒ 不变量】+ 甲 pre-worn 4
netherite（终 damage 0）+ 库存 h0 bow / h1 箭 60 / h2 面包 3 + **glowstone
543 末地光带**（路线 trail + 环带 lattice z−3/−5/−7/−9 + x17 列 + ±45 角列
= 末影人 0 结构性压制，PITS 495②④ 否决史）+ 预挖 56（y50/51 盘 r2.24）+
**fill 29 obsidian**（25 爆坑 = 2×r3 圆并集 13+13−1 精确集 + 4 坑柱——orb
y53 地面真值根 ㉓）；mobs TRUE（dmo world-spec 显式 pin）+ speed 6 +
view_distance 8 + sim 3。

**龙时间表**（p1a24 实测，15-f 采样窗）：spawn f418 (0.5,58,0.5) →
strafe#1 f2040–2250【火球 f2034/f2185】→ perch1 (3780,3795] 箭
f11399–16199 draw（hit f11505–16305）→ takeoff f16305（第 11 箭同帧）→
perch2 (16800,16815] → takeoff f22110 → perch3 (23760,23775] → takeoff
f29070 → strafe#2 f32340–32550【火球 f32331/f32482】→ perch4 (35685,35700]
→ **kill f39549**（第 41 箭 draw f39445）；perch 间隙 497/1662/6627-f（流
定案不可裁剪）；perch 契约 = 到达 A（td<0.5 latch）→ check A+75+480k，
out-range 重 arm 480-f 无 growl，起飞 = 4 吐息/perchDamage>50/>150-m/死。

**仪式段定案**（PITS 495㉖㉗ 后终版）：死亡 D=f39549 → 升天 60-f + 23 orb
@5-f（f39614–39724，落 y53 fill 顶，band x−0.9..1.89 z−0.27..1.89）+ wail
≈f39849 + 移除 (39780,39795]；orb 收集 = **单 dip 入口 + 单 sweep**：
RET→(17.5,−3)→(−0.9,−3)（18.4-m 缓行 + 升天凝视）→ dip 入口 z-leg
（x−0.9 列全切片，z−1.7 step-up y54，z−0.3 step-down = arm ≈f40255）→
sweep x-leg 2.8-m（z0.8 行过 orb 簇，60-f 倒计时内 rest 区内）→ **travel
f~40315 from (0,53,−1)** → overworld (0.5,54,0.5)；终 hunger 18 / xp 200 /
0 orb 余。

**44 盒 MC 龙模型**（`docs/archive/dragon-model-mc-reference.md` 逐字：
1.8.9 ModelDragon 源码核证）：16×8 hitbox（现 8×4 翻倍，盒底 = AI 锚点
不动 = 战斗日程逐位继承 PITS 495㉚）/ 翼展 15.5（主臂 3.3 + 翼尖 3.7，tips
x±7.75）/ 身 4 + 颈 5×0.625³ + 尾 12 渐细 0.625→0.25 + 头 6（吻 0.75×
0.3125×1 + 鼻孔 + 顶鳞）+ 颚 1（0.75×0.25×1）+ 翼 4 + 腿 12 三段式（静态
垂腿 = 规格「腿摆可省」）；swings 5（主翼 0.2 同相 + 翼尖 0.75 半周折叠 +
颚 0.2——PITS 495㉜ X 轴唯一旋转面近似）；3 既有 tile 复用 + 1 新程序化
tile（atlas 179→180 幂二零移位，既有 tile 字节恒等 + census/FNV re-pin 净
零）；A/B 旧 8×4 同路径面积 1.29×/8.17×/1.42×（「太小很简陋」解决实证）；
接触面 = perch 盒底 y56.5 > 玩家头 54.82 1.68-m 悬空（战斗站位无接触
约束）+ 仪式段零重叠（hp 20 恒定实证）。

**hint 9 条**（字形核证）：末影龙讨伐 / 来到末地 / 先破掉亮点 / 弓射末影龙 /
末影龙死了 / 出口传送门返回 / 回到主世界 / 末地之旅 /（战斗间隙措辞族）。

**门 257 全 PASS（主会话独立执行）**：3048/3048（DataPinned re-pin 44 盒
+ swing 日程 + face 映射，净零，-Werror 0）+ **S2 双臂用户 config**（save
RAW **A==B EXACT 5135 B** + savenorm + 终态 pin 全中：overworld
(0.5,54,0.5) / hp 20 / **xp 200** / bow dmg 45 / 箭 15 余 / 面包 1 余 / 甲
damage 0 / egg (0,54,0) / 晶 0 余 / orb 0 / 实体双维 0 / time 0.38208333）+
**pacing 四向 RAW 恒等**（A/B 6× + D --demo-speed 1 全片 11.3-min 墙钟 + P
--probe = 5135 B ×4）+ **canary 4 ×2 RAW+savenorm EXACT**（hhdragon 探针
门 + 天空 End-scoped + 模型数据面 = 三面零 sim）+ 空闲审计 **1358 张零
同态**（max 0-f，主会话独立复算；跨跑 8/1358 全黑读回竞态 = PITS 495㉛
环境面，权威 = save）+ 模型 scan 48 张 ×2 逐字节 + 扇动 121k 动 px/15-f +
交图 10 帧（opencode-sessions/dragon_v2_preview/fullres/）+ --list-demos
交叉检 40755f。**40755-f = 11.3-min 超 3–10-min 档裁决记偏离**：RNG 定案
不可裁剪——41 箭（HP/箭伤整除）+ 4-perch（perchDamage>50 起飞门）+ 480-f/
箭（out-range 重 arm 契约下限）+ 间隙 497/1662/6627-f（龙流定案，作者零
控制）+ 6 晶前置（回血追平面）= 流下界；A 真实弓战裁决含此偏离。
**零 format / sim 3 不 bump / banner 3.53.0**；PITS 495 三十四坑。

**v3 重拍（12-14，用户实机报障「满弓射龙时龙头（非屁股）对玩家」**：
西侧镜像站位 RET' (−15.74,53,0.5)（distH 16.6 > detect 16 = 0 growl/0
cloud 结构性不变）+ 满弓 draw ≈ (−5.35,53,0.385)（v2 H131 hold 于
10.24-m 腿 = +1.9-m 过冲落龙头 (−3.04,62,0.44) 正下方 0.4-m = 正面
特写，稳定 0.16-m 漂移环 v2 孪生）；**场景 v2.1 = v2 + x-16 光列 54
格**（y52，z −4..49；z ±50 两格 = 既有 z±50 行覆盖，列光源总 56 =
x17 列 56 格精确镜像；md5 29c40e36 → **f763027c**，4069 B 幂等 ×2，
end journal 628 → 682，glowstone 543 → 597；主会话 12-14 裁决批准）——
根因 = v2 光带是东线 route trail，西侧路线 4-6-m 生成环黑
（末影人 spawn_max_light 0 + 确定性首有效格环扫 = 必生：probe 实证
f9780 首生 / f11205 cap-4 / 瞬移入龙 hover AABB 推龙 +2.5/+4.1-m 毁
龙流 + 近战杀 demo 玩家 f12010）；timeline v3 = **41860f 11:37**：
41 箭 4-perch 11+11+11+8 不变 + A 钉重测 [A1 3934 v2 继承 / A2 22605 /
A3 27915 / A4 36810]——perch1 takeoff f16305 v2 位级，strafe 瞄玩家 →
v3 终点镜像 (−4.41,57.22,12.79) → perch1 后调度 RNG 重决（perch2
f22485 / perch3 f27795 即 15-f 即时复 perch / perch4 f36690）/
kill f40530-40545 / 升天 40545 / 移除 40785 / travel f~41400 from
(1,53,0) 落 (0.5,54,0.5) 精确静止【s7 = 框柱 x-2 行 legC + 入口
legS(arm) + 东 pass legE 的 60-f 预算设计，p13 单柱版 arm+60 超 18-f
门内捕获】；终态钉 overworld (0.5,54,0.5) / hp 20 / xp 200 / bow 45 /
箭 15 / 面包 1 / 甲 0 / 饥饿 17 / egg (0,54,0) / 晶 0 / orb 0 / 实体 0
/ time 0.4127777777772681 / end journal 714 {air 62, gs 597, obs 54,
egg 1}；save RAW A(6×)==B(6×)==P(probe)==D(1×) 5319 B 四向恒等。
门内捕获 7 坑（PITS 497 素材：① 西侧暗环末影人必生【场景裁决物：
x-16 光列 54 格候选 + 逐格 diff + 无替代西侧设计证明】② 场景光列主会
话批准 ③ look_point land 未捕获 → 输入重叠 strafe 斜漂 s7 终点
(2.36,−0.39) 框柱顶无 travel ④ travel 于 coast 期发令 +2.28-m 落漂
【60-f 预算 = arm 后余腿 + rest ≥10-f 硬约束】⑤ H 重标定 release
−19-f → takeoff 相位移 → 龙 ambient 1/frame 流相位漂 → A 钉全废
【站位镜像必须沿用 v2 H131 hold】⑥ 单东柱 pass 西侧 2 orb 未吸
xp 182 + end_xp 2 ⑦ strafe 瞄玩家 = 流非纯位级：perch1 后调度 RNG
重决不可跨版搬运）。

**v4 时长减半（12-14，用户实机「11:37 龙战节奏确实挺长的，可减半」）**：
41860f 11:18 → **21303f 05:55（−20557f = −49.1%）**。三杠杆全在作者/
场景数据面【src/ 零触碰，sim 3 / format 33 / banner 3.53.0】：
① **箭周期 480→200f**【满拉机制下限 + 41 箭 probe 全中；v3 STANCE'
往返 12.16-m / 280f 逐箭全裁；RET' 实测 (−15.743,53,0.469) distH 16.61
> detect 16 全程 = 0 growl/0 cloud 结构性加强；弹道 65°【4-m STANCE'】
→ 52°【16.6-m RET'，盒近缘 8.61-m，窗 [42°,59°]，38° 全打地 = PITS
498③】；② **s4c/s4d/s4a/s6 冲刺化**【walk 4.3→5.6 b/s + look-tier
2.0 rad/s + margin 收紧：s4c 7019→5647f / s4d 1364→1133f / s4a
818→500f / s3 sweep 300→240f】；③ **场景 seedhunt**【龙 RNG =
currentSeed()^kSaltDragon（spawnDragon 的 seed xor）→ 间隙是场景 seed
的函数；16 候选 hunt 唯一完整 ≤21500f 解 = seed **123456796**，次优
≥27000f；gap 9675→**3316f** = 3270/31/15】。场景 v2.2 = v2.1 + 仅 seed
字段（123456789→123456796，md5 f763027c→13fbf33d，journal 逐格不动）。
探针对照：4 perch entry/arrival P1 5775/5895 → P2 14010/14145 → P3
16380/16396（即时重驻）→ P4 18630/~18631（即时）；**kill f20250** /
升天 20250→20490 移除 / travel 落 (0.5,54,0.5) 精确；6 晶破碎点名
（出口 f1663/f1860 + 塔 f3388/4840/6145/7599）；0 伤害（ph 恒 20，
6 火球 0 命中）/ End 零非龙实体 / hint 9 条逐字不变。终态钉：
pos/hp20/xp200/bow45/箭15 同 v3；hunger 18 sat 1 / time 0.84175 /
面包 2 / end journal **714 格逐格 0 diff** {air62, gs597, obs54, egg1} /
OW journal = seed worldgen 预期差 / kill.ender_dragon 1。门臂：
3048 + S2 双臂 save RAW A==B + pacing 四向 RAW 1790f793 5903 B
（6××2 + 1× + probe，全 --frames>total）/ 空闲 710 帧零静帧 /
canary 4 跨树 save RAW EXACT ×4 / S1 双锚 / author ×2 / 交图 9 帧
（/tmp/opencode/ve6/fullres/）。**记偏离（主会话裁决接受）**：返程后
20865f+ 平台南缘外新 spawn 猪×2 羊×2（距玩家 3.5-7-m 低 1-2-m，零物理
干涉，走廊/portal 区 0 侵入）——字面 bbox 淘汰项，但 seed 796 为 16
候选唯一 ≤21500f 解，批 2 未跑（期望命中 ~19%）。PITS 498 十坑。

## ⑬ guide_drown 水下闭气与逃生（门 260，12-15）——生存章 seq 2

**14514f 04:01**（目标 3:00-4:20 ✓）。SURV-2 氧气首演示（150 氧 = 15s、
氧尽 2HP/s 溺伤穿甲无效、眼出水瞬充）+ 磁吸水下拾取 + 2-deep 池/水下
隧道/双 step 台阶上岸。测量驱动 16 轮（pn1-pn16），氧曲线逐帧钉：
E2 眼入水 f2541 / E0 f6090 / o2=0 f6984（E0+894）/ 首伤 f7134 hp18
（E0+1044）/ 次伤 f7284 hp16（E0+1194）/ 回充 f7409（眼出水早于浮面
26f——2-deep 池几何红利：上浮 5-f 眼先出）。**场景**（gen_guide_drown.py
+ mk_scene，md5 0f2e9b9b 幂等 ×2，9341 B）：20×16 平台顶 y54【16×16
装不下 4+6+3 内容列 = 偏离记档】SURVIVAL time 0.25 seed 123456789 +
主池 4×4 双源水 32（水面 y54 齐平台，池底脚 52 眼 53.62 入水）+ 隧道
x10..15 z7..8 双源水 24 + stone 封顶 12 + 第二池 3×3 双源水 18 + 台阶
= 单格挖除 (17,53,5) → step A 顶 53 + step B 顶 54 双 step-up 链 +
entities 形 iron_ingot×2 主池底 / diamond×1 第二池底 + **mk_scene 两新
strict 面**【entities 3 键封闭 + save item-kind 全形展开 / strip_fires
（worldgen 火 y<50 翻 air + fires[]，y≥50 点名拒收——PITS 385 族第四
案：4 团 y35 地下火 remaining 墙钟漂 gzip 1 B）】。12 拍：P0 环视 →
俯看池底 → walk-off 入水下潜 → 磁吸铁×2 → 上浮回充 → **逃生链**
（jump-fall 入水 → 隧道 9.3-m 游 o2 149→17 → diamond 85-s 捡取
【120-s despawn 红线内——beat 重排根 PITS 499②】→ 双 step 上岸）→
走回主池 → **教学性憋过头**（o2 耗尽 → 2HP/s ×2 → 上浮回充血停）→
浮面游出 → 平台巡视 4 组 → E 面板展示 → bookend 回 P0（dpos +0.031/
+0.038）。终态钉：pos (3.5307,54,13.5382) / **hp 20**（溺 16 + 自然回
血 4 步全实测）/ oxygen 满 / hunger 10 / iron×2 h0 + diamond×1 h1 /
entities [] / 源水 32+24+18 精确 / 台阶双块 / fires [] / time 0.653167
/ format 33。门臂：3048 + S2 双臂 save RAW A==B + pacing 四向 RAW 恒等
eeb43193 ×4【全 --frames>total】+ 空闲 483 张 0 静帧 + author ×2
88a83a10 + canary 4 跨树 + S1 双锚 + --list-demos 04:01 交叉检 +
hhair 探针面【game_init.cpp +29 行，probe 门内每帧 o2/dt/eye/hp，非
probe 零面】；PITS 499 十一坑。零新玩法 / 零 format / sim 3 / banner
3.53.0。


## ⑬② guide_fire 火与熔岩中的护甲（门 261，12-15）——生存章 seq 3

**13380f 03:43**（返工终形；初稿 12407f 4 项偏离 → 主会话裁决「①接受
+ ②③④返工」）。V3-15 netherite 三抑制首演示：campfire 点燃（5HP/s
燃烧阶梯 20→17 实测）→ 4 件 RMB held-piece 穿甲 → **穿甲踩火 254f
零伤**（isInFire 视觉保留 ∧ hp 恒 ∧ accumulator 重置读）→ **穿甲趟
熔岩沟双程 inLava 各 76-f hp 恒 20**（水/熔岩物理差：1-deep 动量横渡
= 沉底 swim-pace 1.67 b/s 非水面 walk-pace——probe 实证记偏离）→ 东侧
iron×4 磁吸（98-s 捡取 = 120-s despawn 红线内，B6 甲展示 900→300f
前移时序）→ 进食 1 面包（hunger 15→20，满腹拒收真前置）→ 火把放置
(14,54,7) → 返程趟沟 → 巡视 → E 面板 → bookend。场景 md5 46b0fd9e
幂等 ×2（16×16 平台 + 熔岩沟 48 格 level-8 全源密封零 churn + campfire
LIT + 铁×4 entities + 热栏甲 4/torch 3/bread 2）。**裸装熔岩试伤 =
记偏离不演示**（代码事实 inLava 点火门内 9HP/s 1-s 即 -9 = 教学不可
行，主会话裁）。终态钉：pos ≈P0 / hp 20（MIN 17 未致死）/ 甲 4 件
damage 0 / iron×4 + torch×2 + bread×1 / entities 0 / fires [] / 熔岩
48 格稳定 / campfire LIT 1 / format 33。工具链增量：**face_exact**
（look_point 精确 yaw——face_to 1.1-rad 容差最坏 63° 提前转正 = 趟沟
漂移根）+ mk_scene fires 面 + hhfire 探针面（+held/hunger/sat 字段，
probe 门内零 sim）。**门臂（门 261 全绿 10/10）**：3048 + S2 双臂
save RAW A==B eca12120 + pacing 四向 RAW ×4（全 --frames>total）+
probe 断言【点燃 f2845 / 趟沟双程 inLava 152 行 hp 恒 20】+ canary 4
跨树 EXACT ×4 + S1 双锚 + 空闲 466 零静帧 + author ×2 +
--list-demos 03:43；终态 campfire = extinguished【踏灭机制 tag
douse】。PITS 500 七坑。零新玩法 / 零 format / sim 3 / banner
3.53.0。



## ⑬③ guide_enchant 打怪附魔（门 262，12-15）——生存章 seq 4

**12501f 03:28**（目标 3:00-4:20 ✓）。XP（V2-11 整数曲线）+ 附魔
（V2-12 确定性三行 offer）双系统首演示。夜窗骨架 = guide_night v2
同款形（40×26 平台 + time 0.55 + day_length 150 pin + **seedhunt
seed 260 首批 2 僵尸 + 2 被动**【补位 0 = cap 满员结构性安全】）。
**剑 vs 弓裁决：项目无 iron_sword 物品**（近战 = 手持 attack_damage：
空手 1/弓 1/镐 3，zombie 20hp——数据面 fact）：镐近战实测 18+ 击
hp 20→9.2 + 镐耐久 −24 vs 弓 8 箭双杀 7 击 4.2 伤（甲内）镐 0 损
→ **定弓记偏离**（回退条款触发）。beat 13 拍：P0 → E kite 11-m
（f250 起步 = z1 接触 f322 前零开场伤）→ 弓 4 箭 ×2 kill f1211/
f2095 → **orb 双磁吸 45→50→55 = f2163 升级帧 lvl 4→5** → 走工作区
→ 挖 lapis_ore ×2（0.56-s/格真时长）→ **补第 8 书架** (7,54,-11)
【B 7→8 = offer 三行全差 x3/5/14→x4/7/18，poolLevel 影响 live +
Python 镜像双验证】→ RMB 台 → 物槽镐 + lapis 槽 → **LMB 第一行
f5798：xp 55→7（扣整级保余数）+ lapis 7→5 + 词条 {efficiency:1,
unbreaking:1} + xpSeed 推进** → 关面板返还（镐→h0 / lapis 5→h3
合并）→ E 面板词条展示 → 二开 re-roll 行差（xpSeedStep 实证）+
LMB no-op【已附魔排除面】→ 巡视 + bookend（落点 (19.479,-12.999)
= P0±0.02-m 一次 re-pin 收敛）→ 终帧 t0.939 夜 2 黎明前。终态钉：
pos/hp 20【7 击谷底 15.8 f2066 → 面包 → 回血满】/ xp 7 / kill.
zombie 2 / h0 镐 dmg2+词条 / h1 肉×2 / h2 弓 dmg8 / h3 lapis×5 /
甲 4 件 dmg7 / hunger 18 / entities [] / 台+书架 8 / 矿余 2 / format
33。场景 md5 22653182 幂等 ×2（seed 260；mk_scene +player.xp/armor
两 strict 面——预置 xp 45 + netherite 四件预穿 = prepared-start +
guide_dragon 先例）。**首 offer roll 种子无关**（worldSeed^xpSeed
xor 抵消 = kXpSeedInit 常数）→ **tablePos 才是杠杆**（扫 168 格定点
(5,54,-11) 双词条行——PITS 501②）。工具链增量：**enchant_offers.py**
（offer roll + EnchantLayout 纯函数 Python 镜像，splitmix64 逐位掩码
纪律 PITS 501⑩ + levelForCost 最高档向下 ⑪，C++ 4/4 行 +
xpSeedStep 验证）+ arrow_aim.py（弓弹道 aim 求解器 night_aim 范式，
2-6-m 短程弧全面）+ vw3_seedhunt.py（编排器单入口）。**偏离 6 项
全接受**：①无剑→弓 ②xp 45 预置【首行 xpCost 4 需 lvl≥4，纯击杀
11 只不可行】③甲预穿 ④标题「打怪附魔」【升/经 缺字】⑤面包终态 0
【实测 7 击 vs spec 0-1 伤前提】⑥短程弓弧【双僵尸贴身约束】。
hhxp 探针面（+63 行 probe 门内：f/pos/xp/lvl/xpSeed/panel{B,it,lap,
o0-o2}/hp，非 probe 零面）。**门臂（门 262 全绿 11/11）**：3048 + S2
双臂 RAW c977b660 + pacing 四向 ×4 + probe 断言（升级 f2163 / apply
f5798）+ canary 4 跨树 EXACT ×4 + S1 双锚 + 空闲 416 零静帧 + author
×2 + --list-demos 03:28；终态钉独立解析全中（附魔词条直接入档 =
强形）。PITS 501 十四坑。
零新玩法 / 零 format / sim 3 / banner 3.53.0。


## 资产 / 纪律

- dmo 9717f（2:37；初版 11590f 含吃完 360° 巡视 1870f，用户第三轮反馈砍除）/ scene 4675 B（gzip pin 手术 v2）/ index length 重钉。
- 逐支提交（验收后单独 commit，永不 `git add -A`，config 不入库）。
- ⑫①/⑫②/⑫③ 资产：guide_nether scene **v3**（2692 B md5 d4486e32，= v2
  2714 B md5 cbc38896 −14 obsidian 环 + 4 泥土脚手架 + h1 obsidian×14
  + nether 表层 patch 266 格）+ guide_netherite scene（2556→3448 B
  演化，终 md5 41d382cb：overworld 框点亮 6 states + 基地熔炉预点
  燃料 + nether patch 399 格 + 4 矿洞 + 预置返程门 26 块 6 states +
  玩家 nether 开局）+ **guide_end scene（1954 B md5 48682fc6，=
  guide_dragon v1 手术：库存只留 h0 ender_eye×12）**；dmo ①
  **6748f v3 手建**（v2 2817f 留存 ⑫① 段）/ ② 6358f / **③ 5733f**
  （均 speed 6 + view_distance 8 + mobs false + sim 3）；
  index dimension 章 4 条全交付（④ = guide_dragon 重拍完成，length
  15214→40755→41860 重钉【v3 12-14】）；⑫① v3 工具 =
  build/patch_guide_nether_v3.py 对（v2 工具对留存作历史）；⑫③ 工具
  = build_guide_end.py + patch_guide_end_scene.py +
  patch_guide_end_index.py（index 保真更新器，no-op round-trip 字节
  恒等）；**⑫④ 资产（v3 终态）** = guide_dragon scene **v2.1**
  （4069 B md5 f763027c 幂等 ×2 = v2 3882 B md5 29c40e36 + x-16 光列
  54 格【西侧站位覆盖，12-14 主会话裁决】：点亮门 21 格零 states
  rescan 环 12 完整 + 甲 pre-worn + bow/箭 60/面包 3 + glowstone 597
  末地光带 lattice + 预挖 56 + fill 29 + mobs TRUE 显式 pin）+ dmo
  **41860f v3 真弓战**（西侧 RET' 站位龙头正对；v2 40755f 留存 ⑫④
  段；speed 6 + view_distance 8 + sim 3）+ **ender_dragon.json
  44 盒 MC 模型**（md5 fc7f3ead，1.8.9 ModelDragon 源码核证——规格
  权威 `docs/archive/dragon-model-mc-reference.md`，旧 8×4 盒备份
  /tmp/opencode/ve4/ender_dragon_v1_backup.json）+ ⑫④ 工具 =
  build_guide_dragon_v2.py + patch_guide_dragon_v2_scene.py（v2 留存
  历史）+ **build_guide_dragon_v3.py + patch_guide_dragon_v3_scene.py
  + guide_dragon_v3_segments.json**（v3 终态）。
- **⑫④ v4 终态（12-14 减半）** = scene **v2.2** 13fbf33d（v2.1 + 仅
  seed 123456796，journal 逐格不动）+ dmo **21303f 05:55** md5 6e2044ff
  + timeline a9c38b68 + index 76978c43（length 41860→21303）+ 工具
  build_guide_dragon_v4.py + patch_guide_dragon_v4_scene.py +
  guide_dragon_v4_pins.json（v2/v3 工具留历史；*_segments/pins.json

- **⑬ survival 章第二支（12-15 新增）** = guide_drown「水下闭气」
  **14514f 04:01**：scene 0f2e9b9b 9341 B（20×16 平台 + 主池 32/隧道 24/
  第二池 18 双源水 + 台阶单格挖除双 step + 铁×2/钻×1 entities）+ dmo
  88a83a10 + index survival seq 2 + 工具 gen_guide_drown.py +
  build_guide_drown.py + guide_drown.json spec + **mk_scene 两新 strict
  面（entities / strip_fires）** + hhair 探针面（game_init.cpp +29，

- **⑬② survival 章第三支（12-15 新增）** = guide_fire「火与熔岩中
  的护甲」**13380f 03:43**：scene 46b0fd9e（16×16 平台 + 熔岩沟 48
  格 + campfire + 铁×4 + 热栏甲 4/torch 3/bread 2）+ dmo 87330b53 +
  index survival seq 3 + 工具 gen/build_guide_fire.py + guide_fire.
  json spec + **mk_scene fires 面** + **face_exact 走位 helper**
  （face_to 容差漂移根修）+ hhfire 探针面（game_init.cpp +59）；

- **⑬③ survival 章第四支（12-15 新增）** = guide_enchant「打怪附魔」
  **12501f 03:28**：scene 22653182（40×26 夜窗平台 seed 260 + 附魔台
  (5,54,-11) + 书架 7（demo 补第 8）+ lapis_ore ×4 + 热栏 镐/弓/箭
  8/书架 1/面包 + 预穿 netherite 四件 + 预置 xp 45）+ dmo e9a1de27 +
  index survival seq 4 + 工具 gen/build_guide_enchant.py +
  arrow_aim.py + vw3_seedhunt.py + 剑弓裁决工具对 + **enchant_offers.py
  （offer roll + EnchantLayout 纯函数 Python 镜像，逐位验证）** +
  mk_scene +player.xp/armor 两 strict 面 + hhxp 探针面（game_init.cpp
  +63）；详见「⑬③」节。  详见「⑬②」节。  probe 门内）；详见「⑬」节。  = gitignore 本地）。
- 重拍批 ①–⑩ 全完成（⑦ = 测量驱动建造编译首支，门 246；⑧ = 宫殿全修
  重拍 + 节奏族【speed 字段/N 捆绑/去抖】+ 呈现修，门 247；⑨ =
  materials v2 场景参考范式重做 + (c) 合并案，门 249；⑩ = river
  场景参考范式 + mobs pin 首个带 C++ 内容相位，门 250；后续新 demo
  走 `docs/V3-26-BUILD-AUTHORING-ARCHITECTURE.md` 底座，不重造工具链）。
