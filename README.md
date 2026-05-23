# 太阳系 · 小朋友的演讲

给中班小朋友做的太阳系演讲幻灯片。纯视觉、无文字（小朋友看图自己讲），含 14 页：

1. 宇宙
2. 银河系
3. 太阳系全景（8 行星绕转）
4–12. 太阳 + 水金地火木土天海（带氛围背景的会动星球）
13. 站在月球看地球 + 宇航员阿姆斯特朗
14. 爱护地球

## 在线观看

- 演讲幻灯片：https://hxppk.github.io/taikong/
- 原版可点击的交互式星球图：https://hxppk.github.io/taikong/interactive.html

## 离线 / 任意电脑双击打开

`太阳系演讲.html` 是单文件版（约 5 MB），把所有图片以 base64 内联了进去，不依赖网络、不依赖 `assets/`、不需要服务器，**双击就能放映**。

## 文件

- `index.html` — 网页版演讲幻灯片（首页，引用 `assets/`）
- `interactive.html` — 原来的可点击星球交互页
- `太阳系演讲.html` — 自包含单文件版
- `assets/*-bg.png` — 各星球 / 宇宙 / 银河系 / 月面 / 爱护地球 氛围图
- `build_standalone.py` — 改完 `index.html` 后跑 `python3 build_standalone.py` 重新生成单文件

## 操作

← → / 空格 翻页，点底部小圆点跳页，手机滑动也可以。
