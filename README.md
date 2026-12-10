<div align="center"> 
<h1 align="center">贴吧签到助手</h1>
<img src="https://img.shields.io/github/issues/LuoSue/TiebaSignIn-1?color=green">
<img src="https://img.shields.io/github/stars/LuoSue/TiebaSignIn-1?color=yellow">
<img src="https://img.shields.io/github/forks/LuoSue/TiebaSignIn-1?color=orange">
<img src="https://img.shields.io/github/license/LuoSue/TiebaSignIn-1?color=ff69b4">
<img src="https://img.shields.io/github/languages/code-size/LuoSue/TiebaSignIn-1?color=blueviolet">
</div>

# 简介

用的是手机端的接口，签到经验更多，用户只需要填写`BDUSS`即可，使用Github Actions自动签到。

# 功能

+ 贴吧自动签到
+ 签到结果推送到个人微信（PushPlus或ServerChan）
+ 兼容企业微信群机器人通知

# 使用方法

## 1.fork本项目
### 必须检查的仓库设置

1. 确保 `Settings -> Actions -> General` 中 Actions 处于启用状态。`tieba.yml` 中的 `workflow-keepalive` job 已配置 `actions: write` 权限，无需授予仓库 `Read and write permissions`。

2. 确保仓库没有被 Archived（Settings -> General -> Danger Zone: Archive repository）。

## 2.获取BDUSS

在网页中登录上贴吧，然后按下`F12`打开调试模式，在`cookie`中找到`BDUSS`，并复制其`Value`值。

![](./assets/获取BDUSS.gif)

## 3.将BDUSS添加到仓库的Secrets中

Name | Value
-|-
BDUSS | xxxxxxxxxxx

将上一步骤获取到的`BDUSS`粘贴到`Secrets`中

![](./assets/添加BDUSS.gif)

## 4.配置个人微信通知

推荐使用WxPusher SPT。官方提供免费的个人推送，不需要创建应用：

1. 打开 [WxPusher SPT说明](https://wxpusher.zjiecode.com/docs/spt.html)，扫描页面中的官方二维码。
2. 按提示获取以`SPT_`开头的个人令牌。
3. 安装并登录WxPusher客户端；如需微信提醒，按页面提示绑定启用微信ClawBot。
4. 新增仓库Secret：

Name | Value
-|-
`WXPUSHER_SPT` | WxPusher个人令牌，以`SPT_`开头

ServerChan也可以作为备用渠道：

1. 打开 [ServerChan](https://sct.ftqq.com/)，使用微信扫码登录。
2. 按提示关注并绑定方糖服务号。
3. 复制页面显示的SendKey。
4. 在仓库 `Settings → Secrets and variables → Actions → New repository secret` 中新增：

Name | Value
-|-
`SERVERCHAN_SENDKEY` | ServerChan的SendKey

如果ServerChan额度不够或已有PushPlus账户，也可以配置PushPlus：

1. 打开 [PushPlus](https://www.pushplus.plus/)，使用微信扫码登录。
2. 完成页面要求的认证并关注提示的微信公众号。
3. 复制个人Token并新增仓库Secret：

Name | Value
-|-
`PUSHPLUS_TOKEN` | PushPlus个人Token

同时配置多个渠道时，程序会向每个渠道都发送。原有企业微信群机器人仍可使用：

Name | Value
-|-
`WECHAT_WEBHOOK_KEY` | 企业微信群机器人Webhook地址中`key=`后面的部分

## 5.开启actions

默认`actions`是处于禁止的状态，需要手动开启。

![](./assets/开启actions.gif)

## 6.第一次运行actions

+ 自己提交一次`push`。

将`run.txt`中的`flag`由`0`改为`1`

```patch
- flag: 0
+ flag: 1
```

![](./assets/运行结果.gif)

## 成功了

当前已关闭自动定时签到，不会每天自动运行。需要签到时，在 `Actions -> Daily Tieba Sign-In -> Run workflow` 中手动触发。

签到结果会发送到所有已配置的通知渠道。

## 2026-9-11

+ 增加了推送签到结果到企业微信群机器人功能

## 2026-5-30

+ 代码重构

+ 修改 API 以及签到策略

## 2020-11-01

+ 代码重构

+ 修改签到策略

大大提高一次运行，贴吧签到的成功率，基本很少的贴吧会签到失败。

+ 去除多用户的支持

+ 增加支持server酱推送，可以推送至微信

## 2020-10-19

~~增加支持多账户签到，每个账号的`BDUSS`使用`&&`分割，具体格式如下。~~
