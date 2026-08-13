# 11294-His 测试纯化 SOP（含 TEV 酶切）

> 六步法切除 MBP 标签获得游离 11294-His (63 kDa)，用于酶活检测。His 标签仅用于 anti-His Western 鉴定。

## 一、实验目的

从 MBP-11294-His 融合蛋白中切除 MBP 标签，纯化获得游离 11294-His (63 kDa)，测定其原生酶活，为后续酶动力学研究奠定基础。

## 二、材料与试剂

| 试剂名称 | 用量 | 备注 |
|---------|------|------|
| Lysis / Binding Buffer | 约 1000 mL | 25 mM Tris-HCl, 200 mM NaCl, 10 mM MgCl₂, 5% glycerol, pH 8.0 |
| Elution Buffer | 约 100 mL | Binding Buffer + 10 mM maltose |
| Working Buffer | 约 1500 mL | 25 mM Tris-HCl, 100 mM NaCl, 10 mM MgCl₂, 1 mM DTT, 5% glycerol, pH 8.0 |
| Amylose Resin (NEB) | 10 mL 树脂 | 结合容量约 3 mg MBP-fusion / mL |
| TEV 蛋白酶 | 按 1:20~1:50 摩尔比 | 自纯化或商业 (NEB) |
| 1 M Maltose 储液 | 18.02 g/50 mL 超纯水 | 0.22 μm 过滤，4℃ 储存 |
| 100 mM PMSF | 现用现加 | 异丙醇溶解，-20℃，加 buffer 后 2 h 失活 |
| 10% Triton X-100 | 终浓度 1% | 室温稳定 |
| 1 M DTT | 终浓度 1 mM | -20℃ 分装，加 buffer 后当天用完 |
| Amicon Ultra-15 (30 kDa) | 1 支 | Millipore UFC9030 |
| Amicon Ultra-0.5 (30 kDa) | 1 支 | 微量浓缩 |
| Superdex 200 Increase 10/300 GL | 1 根 | AKTA 分子筛柱 |
| anti-His 一抗 | 1:2000~1:5000 | WB 鉴定用 |
| HRP 二抗 | 1:5000 | WB 鉴定用 |

## 三、操作步骤

### 第一步：Amylose 重力柱亲和层析

1. 4 L 表达诱导后菌液，4℃ 4000 g 离心 15 min，弃上清。
2. 用预冷 Binding Buffer 重悬洗涤一次，4000 g 离心 10 min，称量菌体湿重。
3. 按 1 g 菌体加 8 mL Binding Buffer 重悬，依次加入：Triton X-100 至 1%、PMSF 至 1 mM、DTT 至 1 mM、蛋白酶抑制剂 cocktail、DNase I 5 μg/mL（可选）。
4. 冰水浴超声破碎：功率 30%，工作 3 s / 间隔 7 s，总时间 10-15 min，每 3 min 暂停一次避免过热。
5. 4℃，18000 g 离心 45 min，取上清，0.45 μm 滤膜过滤。
6. Amylose Resin 装柱（约 10 mL 树脂）：5 CV 超纯水冲掉 EtOH → 5 CV Binding Buffer 平衡。
7. 过滤后上清缓慢上样（重力流，约 0.5-1 mL/min），收集流穿 FT。
8. 12 CV Binding Buffer 洗涤，Wash 末段测 A₂₈₀ 应 < 0.1。
9. 5 CV Elution Buffer 洗脱，分管收集每管 1.5 mL，每管立即测 A₂₈₀，A₂₈₀ > 0.5 标"阳性"。
10. SDS-PAGE 确认 100 kDa 条带后，合并阳性管（4-6 管，6-9 mL），记录总体积和 A₂₈₀。

### 第二步：TEV 酶切

1. Amylose 洗脱液（6-9 mL）测 A₂₈₀，计算总蛋白量。
2. 加入 1 M DTT 至终浓度 1 mM，缓慢翻转混匀。
3. 按比例加入 TEV：商业 NEB TEV 按 1 U / 3 μg 底物；自纯化 TEV 按 1:50 摩尔比（TEV : 底物）。
4. 4℃ 旋转混匀仪 30 rpm 过夜（16-18 h）。

### 第三步：Amicon 第一次 Diafiltration

1. Amicon Ultra-15 (30 kDa) 预湿：加 12 mL Working Buffer，4℃ 4000 g 离心 5 min，弃 filtrate。
2. 将 TEV 酶切液加入超滤管，4℃ 4000 g 离心，每 5 min 吹打混匀，浓缩至 1-2 mL。
3. 加 Working Buffer 回填至 12-15 mL，浓缩至 1-2 mL，重复 5-6 轮。
4. 终体积 1-2 mL，麦芽糖 < 100 nM（可用 Anthrone 法验证）。
5. 浓缩液转入 1.5 mL EP 管，4℃ 14000 g 离心 10 min 去聚集体，取上清。

### 第四步：反向 Amylose 重力柱

1. 使用再生或新装 Amylose Resin 柱，5 CV Working Buffer 平衡。
2. Diafiltration 后浓缩液直接上样，流速 0.3-0.5 mL/min（重力流），分管收集每管 0.5 mL。
3. 3 CV Working Buffer 冲柱，合并流穿 FT。
4. FT 各管测 A₂₈₀，A₂₈₀ > 0.2 标"阳性"，SDS-PAGE 确认主带为 63 kDa。
5. 合并阳性 FT 管，记录总体积和 A₂₈₀。

### 第五步：两步 Amicon 浓缩

1. Amicon Ultra-15 预湿后加入反向 Amylose FT（10-20 mL），4℃ 4000 g 离心浓缩至 1-2 mL，每 5 min 吹打混匀。
2. Amicon Ultra-0.5 预湿后转移浓缩液，4℃ 14000 g 离心浓缩至 200-300 μL，每 2 min 吹打混匀。
3. Ultra-0.5 倒置放入新回收管，2000 g 离心 2 min 反向收集。
4. 14000 g 离心 5 min 去聚集体，取上清测 A₂₈₀。

### 第六步：AKTA Superdex 200 分子筛

1. 柱平衡：2 CV 超纯水 0.45 mL/min → 2 CV Working Buffer 平衡，UV 和 Cond 稳定。
2. 方法参数：流速 0.5 mL/min (4℃)，总运行 1.3 CV ≈ 32 mL，上样 500 μL super loop。
3. 注入浓缩样品 200-300 μL，切换至 Inject 位，启动运行（约 60 min）。
4. 分管收集（0.25-0.5 mL/管），UV > 20 mAU 启动。
5. 取 11-14 mL 处主峰各管 SDS-PAGE，63 kDa 条带最纯最浓的管合并。
6. 合并后测 A₂₈₀，anti-His Western 鉴定，浓度测定，分装，-80℃ 保存。

## 四、注意事项

- Diafiltration 必须在反向 Amylose 之前：洗脱液中麦芽糖会竞争性占据 Amylose 结合位点，必须先去除。
- TEV 可直接在含麦芽糖的洗脱液中进行：麦芽糖不抑制 TEV 活性。
- 反向 Amylose 只能去除 MBP，TEV 留于 FT 中由分子筛分离。
- 超滤浓缩时 retentate 体积绝对不能低于 0.5 mL（Ultra-15）或 100 μL（Ultra-0.5），膜干燥会导致蛋白不可逆变性。
- 全程 4℃ 操作，DTT 现配现用。
- PMSF 剧毒，戴双层手套。
- SDS-PAGE 和 anti-His Western 在 Amylose 首柱洗脱后、TEV 酶切后、分子筛后三个节点均建议检测。

## 五、结果与讨论

总产量 > 0.5 mg/L 菌液为合格；TEV 切割效率应 > 80%；反向 Amylose FT 中 42 kDa MBP 残留应 < 5%；分子筛主峰应单峰对称，与 TEV 峰完全分开；anti-His Western 在 63 kDa 处阳性。

如测试显示 MBP 不影响酶活（MBP-11294 与 11294-His 活性一致），后续大批次纯化可省去 TEV 步骤。

---

!!! tip "小技巧"
    用三个反引号 ``` 可以插入代码块，用 `!!! note` 可以插入提示框。
