# 椎名真昼 Codex V2 动画桌宠

一个可直接安装到 Codex Desktop 的 V2 自定义动画桌宠。角色基于浅金长发、熊耳耳机、格纹服装与蓝绿色抱枕的统一视觉设定，包含待机、拖动行走、任务状态动画和 16 方向注视。

<p align="center">
  <img src="docs/qa/idle.gif" width="190" alt="椎名真昼待机动画">
</p>

## 动画预览

| 向左拖动 | 向右拖动 | 挥手互动 |
|:---:|:---:|:---:|
| <img src="docs/qa/running-left.gif" width="180" alt="向左走路动画"> | <img src="docs/qa/running-right.gif" width="180" alt="向右走路动画"> | <img src="docs/qa/waving.gif" width="180" alt="挥手动画"> |

<details>
<summary><strong>展开查看完整 8×11 动画图集</strong></summary>

![Codex V2 完整动画图集](docs/qa/animation-contact-sheet.png)

</details>

<details>
<summary><strong>展开查看 16 方向注视</strong></summary>

![椎名真昼 16 方向注视](docs/qa/look-directions.png)

</details>

## 功能

- 待机呼吸、眨眼与轻微身体起伏
- 向左、向右各 8 帧拖动行走动画
- 挥手、跳跃、失败、等待、任务运行中、审阅状态
- 16 个光标注视方向
- 8×11、1536×2288、RGBA WebP 的 Codex Sprite V2 图集
- 纯 Python 标准库安装与基础格式校验

## 安装

确保已安装 Python 3，然后在项目目录执行：

```powershell
python install_pet.py
```

安装完成后，进入 Codex 的宠物设置，刷新自定义宠物列表并选择“椎名真昼”。

## 文件结构

```text
install_pet.py       安装和 WebP 格式校验
pet.json             Codex 自定义宠物清单
spritesheet.webp     V2 动画图集
docs/                课程报告及验收材料
```

## 技术说明

`pet.json` 使用 `spriteVersionNumber: 2`。图集每格为 192×208 像素，共 8 列、11 行；各行依次对应待机、向右走、向左走、挥手、跳跃、失败、等待、任务运行中、审阅和两行注视方向。

项目经过图集尺寸、透明通道、色键残留、有效格位、方向语义与动画连续性检查。AI 参与了协议分析、动画资产生成、安装脚本编写和质量验证；项目重点是通过多轮约束与反馈控制生成结果，而非接受一次性输出。

## 说明

角色形象仅用于课程作业与个人学习展示。公开传播或商业使用前，请确认相关角色与参考素材的授权范围。
