# Muse 批量投递简历 Skill

给 Muse 用的批量投递简历工作流：从一份结构化简历出发，批量投校招或社招岗位，自动填表或发投递邮件，每家单独记录防重复，卡住的岗位挂起记入待处理，验证码走 iPhone 快捷指令转提醒事项加 iCloud 网页版读码通道。

本仓库只含方法和空白模板，不含任何人的真实简历信息。

## 安装

把仓库里的 `job_application_batch` 文件夹放到你 Muse 的 `~/workspace/custom-skills/` 下面：

```text
~/workspace/custom-skills/job_application_batch/SKILL.md
```

重新打开 Muse 对话，问它「你能找到批量投递简历这个 skill 吗」，能搜到 `job_application_batch` 就装好了。

也可以直接把这个仓库链接发给你的 Muse，让它照着安装。

## 第一次使用

1. 对 Muse 说：「用批量投递简历 skill，帮我初始化投递工作区。」
2. 把简历 PDF、成绩单、学信网报告、证件照等文件直接在聊天里发给 Muse，它会存到它自己电脑的 `~/workspace/user/files/`。
3. 配合 Muse 把生成的 `my_resume.json` 填完整。敏感信息只存本地文件，不要发到聊天里。
4. 按 [docs/完整流程.md](docs/完整流程.md) 打通验证码通道、配置飞书 CLI、本机浏览器登录 QQ 邮箱和 iCloud 提醒事项。

## 内容

- `job_application_batch/SKILL.md`：主流程
- `job_application_batch/references/`：简历 JSON 模板、投递记录模板、邮箱投递模板、验证码通道设置
- `job_application_batch/scripts/`：初始化工作区、防重复检查、建投递记录
- `docs/完整流程.md`：从零开始的教学版完整流程
