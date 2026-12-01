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

## 资产 / 纪律

- dmo 9717f（2:37；初版 11590f 含吃完 360° 巡视 1870f，用户第三轮反馈砍除）/ scene 4675 B（gzip pin 手术 v2）/ index length 重钉。
- 逐支提交（验收后单独 commit，永不 `git add -A`，config 不入库）。
- 重拍批 ①–⑦ 全完成（⑦ = 测量驱动建造编译首支，门 246；后续新 demo 走
  `docs/V3-26-BUILD-AUTHORING-ARCHITECTURE.md` 底座，不重造工具链）。
