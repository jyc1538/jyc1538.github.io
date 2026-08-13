# AKTA pure 操作流程

> AKTA pure 蛋白纯化系统的手动操作与自动化编程步骤。

## 一、实验目的

掌握 AKTA pure 蛋白纯化系统的基本操作流程，包括手动操作和自动化编程两种模式，实现蛋白质的纯化与收集。

## 二、材料与试剂

| 试剂名称 | 用量 | 备注 |
|---------|------|------|
| 去离子水 | 适量 | 泵洗用 |
| 结合缓冲液 (Buffer A) | 视实验而定 | |
| 洗脱缓冲液 (Buffer B) | 视实验而定 | |
| 20% 乙醇 | 适量 | 系统保存用 |
| 层析柱 | 按实验需求 | 使用前阅读说明书 |
| 上样环 | 与样品体积匹配 | |

## 三、操作步骤

### 一、手动操作步骤

1. 将缓冲液入口管路浸入去离子水中，废液出口放入废液瓶中。
2. 在软件 "System Control" 模块中，点击 `Manual` → `Execute Manual Instructions` → `Pumps` → `Pump A/B wash`，选择所用流路，点击 `Insert` → `Execute` 进行泵洗。
3. 去离子水泵洗后，将缓冲液入口管路浸入缓冲液中，再次进行泵洗。如有残留气泡，可用注射器排气（A1 和 A2 两个泵头均需排气）。
4. 将收集管放入收集器管架。
5. 确认上样环与样品体积匹配且安装正确。用注射器将去离子水打入注射接口进行洗涤，再用缓冲液润洗，最后上样。上样时去除样品内气泡；样品注入上样环后注射器不可拔出，需等上样完全结束后再拔出。
6. 连接层析柱：
   - 在 `Manual` → `Execute Manual Instructions` → `Alarm` 中设置报警压（柱前压、Delta 压）；
   - 在 `Pumps` 中设置低流速；
   - 在 `Flow Path` 中设置 `column position`；
   - 低流速条件下连接层析柱：用液滴排出上端接头气泡后连接（勿拧紧）；拧开下端接头，有液滴滴出时连接（勿拧紧）；然后依次拧紧上端和下端接头。
7. 在 End 状态下，于 `Manual` → `Execute Manual Instructions` → `Browser` 指定结果保存路径和名称。
8. 平衡层析柱：再次确认报警压和柱位，设置实验推荐流速，点击执行，观察基线是否稳定。
9. UV 基线调零：`Manual` → `Execute Manual Instructions` → `Monitors` → `Auto zero UV` → `Execute`。
10. 上样：`Manual` → `Execute Manual Instructions` → `Flow Path` → `Injection valve`，将 Position 设为 `Inject` → `Execute`，上样完成后将样品进口阀切换为 Load。
11. 洗脱：UV 读数稳定在较低值后，将结合缓冲液 A1 换为洗脱缓冲液 B1，`Manual` → `Execute Manual Instructions` → `Pumps` → `Gradient`，设置 B 浓度为 100%。
12. 蛋白质收集：按峰收集，设置峰收集参数：`Manual` → `Execute Manual Instructions` → `Fraction collection` → `Peak fractionation parameters`，设置 start level 和 start slope；在 `Peak fractionation` 中设置收集管型号和收集体积。
13. 泵洗与保存：将缓冲液入口管路浸入去离子水中进行泵洗；再将管路浸入 20% 乙醇中进行泵洗；最后进行 `System wash`，将整个系统保存在 20% 乙醇中。

### 二、自动化编程步骤

1. 打开 `Method Editor` → `Method Navigator` → 建立文件夹 → `New Method` → 选择纯化方法 → OK。
2. Method Settings：选定预装柱（Column Type）、柱位（Column Position）、流速（Flow rate），并检验预装柱对应的体积和柱前压是否正确。不同柱参数可通过 `Column Properties` 查看。
3. Equilibration（平衡）：检查平衡所需流速和体积（通常平衡至总体积 3–5 CV）。
4. Sample Application（上样）：检查上样流速、上样方式是否正确。如不需收集流穿，`Fractionate` 选 `waste`。
5. Column Wash：设置清洗体积（CV）。
6. Elution：设置洗脱流速、洗脱方式（Gradient elution）、收集方式（Fractionate → using fraction collector → Fractionation settings）。
7. Column Wash：按实验要求设置清洗参数。
8. Equilibration：按实验要求重新平衡层析柱。
9. 保存程序。

## 四、注意事项

- 三大要素：流路、流速、报警压，操作前务必确认。
- 报警压设置必须参考所用层析柱说明书，一般设置值比说明书参数低 0.5。
- 手动操作可能无法保存结果，需截图记录。
- 上样时必须排除样品和管路中的气泡。
- 连接层析柱时始终保持低速并遵循"液滴到液滴"连接原则。

## 五、结果与讨论

纯化完成后分析色谱图和 SDS-PAGE 结果，评估蛋白纯度与回收率。手动操作模式适用于快速测试和方法摸索，自动化编程适用于标准化重复实验。

---

!!! tip "小技巧"
    用 `!!! note` 可以插入关键提示框。
