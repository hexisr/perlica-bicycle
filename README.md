# 佩丽卡骑自行车 · Perlica Bicycle Test

把 Simon Willison 的「鹈鹕骑自行车 / pelican riding a bicycle」SVG 测试题目，替换成《明日方舟：终末地》的佩丽卡（Perlica）。

> Prompt：生成一张《明日方舟：终末地》佩丽卡骑自行车的 SVG。  
> 保留角色特征：白到灰渐变长发、大兽耳与耳羽、蓝黄渐变瞳、黑色颈圈与红蓝吊牌、白色无袖裙、露肩外套、黑色束带与黄色机能配件。

![Perlica on a bicycle](perlica_bicycle.png)

## 成品

| 文件 | 说明 |
|---|---|
| [perlica_bicycle.svg](perlica_bicycle.svg) | 主交付物，纯矢量 SVG，`viewBox="0 0 1200 900"` |
| [perlica_bicycle.png](perlica_bicycle.png) | 由 SVG 以 2× 渲染的 PNG 预览，2400 × 1800 |
| [build_svg.py](build_svg.py) | 生成 SVG 的 Python 脚本（只用标准库） |

## 基于什么 / 实现了什么

**基于**：Simon Willison 的 pelican-on-a-bicycle 提示词测试形式、纯 Python 标准库 SVG 生成，以及《明日方舟：终末地》角色佩丽卡的外观设定（二创）。

**实现**：

- 633 个 SVG 元素、265 条路径，约 62 KB；没有嵌入任何位图（0 个 `<image>`）；
- 自行车是完整公路车结构：前后轮组、辐条、轮毂、碟刹盘、三角车架、前叉、弯把、座垫、牙盘、曲柄、链条和车架标识；
- 佩丽卡以骑行姿态前倾坐在车座上，近侧手握住弯把，双腿处于踩踏相位，头发、外套下摆与裙摆向后飘动；
- 背景为塔卫二风格地形、等高线、科幻建筑、日出光盘与 Endfield 指标卡式排版；
- 生成脚本只用标准库，可重复重建 SVG；PNG 可用 Edge/Chromium 无头渲染。

## 重新生成

```powershell
python build_svg.py
```

若需要重新导出 PNG，可在安装了 Edge/Chromium 的 Windows 上用无头模式以 2× 缩放渲染 SVG 文件。

## 版权与二创声明

- **佩丽卡 / Perlica、《明日方舟：终末地》（Arknights: Endfield）** 的角色、名称与相关设定归 **Hypergryph / 鹰角网络** 所有。
- 本仓库是**非官方、非商业的同人二创**，与 Hypergryph 无关联，也未获得其授权或认可。
- `build_svg.py` 的生成脚本按 **MIT** 发布；`perlica_bicycle.svg` / `perlica_bicycle.png` 包含第三方角色形象，**不属于 MIT 授权范围**，请勿用于商业用途；如版权方要求，会删除相关成品。
- Simon Willison 的 pelican-on-a-bicycle 是测试形式的来源，本仓库没有复制其代码。

## License

代码（`build_svg.py`）MIT；角色成品图见上方版权声明。
