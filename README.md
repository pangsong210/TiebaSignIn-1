<div align="center">
<h1 align="center">贴吧签到助手</h1>
<img src="https://img.shields.io/github/issues/LuoSue/TiebaSignIn-1?color=green">
<img src="https://img.shields.io/github/stars/LuoSue/TiebaSignIn-1?color=yellow">
<img src="https://img.shields.io/github/forks/LuoSue/TiebaSignIn-1?color=orange">
<img src="https://img.shields.io/github/license/LuoSue/TiebaSignIn-1?color=ff69b4">
</div>

# 简介

使用手机端接口完成贴吧签到，只需要配置 `BDUSS`。签到结果通过免费的 `ntfy` 推送到手机或浏览器，不需要注册、不需要认证、不需要申请 Token。

# 功能

+ 贴吧手动签到
+ 签到结果免费推送
+ GitHub Actions 手动触发

# 使用方法

## 1. Fork 本项目

确保 `Settings -> Actions -> General` 中的 Actions 已启用，并确认仓库没有被 Archived。

## 2. 获取 BDUSS

在网页中登录贴吧，按 `F12` 打开开发者工具，在 Cookie 中找到 `BDUSS` 并复制其值。

![](./assets/获取BDUSS.gif)

## 3. 添加 BDUSS

打开仓库的 `Settings -> Secrets and variables -> Actions -> New repository secret`：

Name | Value
-|-
`BDUSS` | 刚才复制的 BDUSS

![](./assets/添加BDUSS.gif)

## 4. 配置免费通知

ntfy 的主题名同时充当频道地址，因此请创建一个较长的随机主题，例如：

```text
tieba-pangsong-7f3d8a91c2
```

1. 在手机安装 ntfy App，或者打开 [ntfy Web](https://ntfy.sh/)。
2. 在 App 中选择 `Subscribe to topic`，输入上面创建的随机主题。
3. 在浏览器中访问 `https://ntfy.sh/你的主题名`，也能查看消息。
4. 在 GitHub 仓库新增 Secret：

Name | Value
-|-
`NTFY_TOPIC` | 你创建的随机主题名

第一次使用时，请在手机系统中允许 ntfy 发送通知。

> 主题名相当于接收密码，不要使用 `tieba`、`signin` 等容易猜到的名称。ntfy 免费公共主题没有账号认证，也不要发送包含密码、Token 等敏感信息的消息。

## 5. 运行签到

项目每天北京时间约 08:00 自动运行一次。GitHub Actions 的定时任务可能出现几分钟延迟。

如需立即补跑，可进入 `Actions -> Daily Tieba Sign-In -> Run workflow` 手动运行。

每次运行只汇总发送一条签到结果。

# 兼容通知渠道

程序仍兼容以下渠道，不需要全部配置：

Name | Value
-|-
`WXPUSHER_SPT` | WxPusher 个人令牌
`SERVERCHAN_SENDKEY` | ServerChan SendKey
`PUSHPLUS_TOKEN` | PushPlus Token
`WECHAT_WEBHOOK_KEY` | 企业微信群机器人 Key

配置多个渠道时，程序会逐一发送。

# 注意事项

+ 每天北京时间约 08:00 自动运行一次，也可手动补跑。
+ ntfy 免注册频道是公开频道，请务必使用长随机主题名。
+ ntfy 是手机 App 或网页通知，不会直接发送到普通个人微信。
