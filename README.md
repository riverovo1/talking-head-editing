# Talking Head Editing · 真人口播剪辑

一套给 Codex 用的视频剪辑 Skill，适合真人口播、产品讲解、创业路演，也可以复用到有旁白的竖屏动画短片。

## 能做什么

- 按原声转录分段、定位剪点、校对字幕，处理断音、吞字和生硬接缝。
- 按台词安排画中画、配图、字幕和品牌动效，先做短样片确认风格。
- 分轨处理旁白、配乐和音效，导出后复核关键帧、字幕和音画切点。

## 安装和使用

把仓库链接发给 Codex，并输入：

> 请安装 https://github.com/riverovo1/talking-head-editing 根目录的 `talking-head-editing` Skill，保留仓库里的 `references/` 和 `scripts/`。

安装后，附上视频或提供本地文件路径。例如：

> 用 `$talking-head-editing` 把这段口播剪成 9:16 短视频。按实际原声校字幕，保留自然停顿。先做一段短样片，确认字幕位置、动效和配乐，再继续剪完整视频。

也可以一起提供文稿、备选录制、品牌素材或参考片。局部音频检查可以复用本机的 FFmpeg；项目用 HyperFrames 时可以用它制作动效和渲染成片。

## 仓库内容

- [SKILL.md](SKILL.md) — 剪辑流程与工具选择
- [参考拆解与视觉制作](references/visual-workflow.md)
- [音频修复与验收](references/audio-and-qa.md)
- [短视频动画、字幕与声音](references/short-form-animation.md)
