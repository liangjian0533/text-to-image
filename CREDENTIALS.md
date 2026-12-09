# API Key 凭据配置说明

本文件说明如何为本项目配置 Runway API Key。三个生成脚本都通过环境变量 `RUNWAYML_API_SECRET` 读取密钥，SDK 会自动把该密钥加入请求头。

## 一、创建 Runway 账户与项目

1. 打开开发者门户 https://dev.runway.com/ 并注册账户。
2. 注册后，页面会提供创建新项目的选项。项目对应你的集成，用于容纳 API Key 与配置。

## 二、生成 API Key

1. 进入项目后，切换到 **API Keys** 标签页。
2. 创建一个新的密钥并为其填写一个可识别的名称，便于日后区分与撤销。
3. 创建与停用密钥需要 Admin 或 Developer 角色。
4. 密钥仅显示一次，请立即复制到安全位置，例如密码管理器。官方不再次以明文返回该密钥，遗失后只能停用并重新创建。

## 三、充值 credits

1. 在开发者门户的 **Billing** 标签页为项目充值 credits。
2. 最低充值金额为 10 美元，按每 credit 0.01 美元计价。
3. 充值需要 Admin 或 Billing admin 角色。
4. 未充值前，API 调用无法使用。

## 四、保存密钥到环境变量

本项目脚本使用 `python-dotenv` 从项目根目录的 `.env` 文件加载环境变量。请在项目根目录创建 `.env` 文件，内容如下：

```
RUNWAYML_API_SECRET=key_你的密钥
```

其中密钥值以 `key_` 开头。仓库自带的 `.gitignore` 已包含 `.env`，可避免该文件进入版本控制。请勿把密钥写进源码、提交记录或聊天内容。

如果你希望在 shell 中临时测试，也可以用环境变量方式传入。macOS 与 Linux 使用：

```bash
export RUNWAYML_API_SECRET="key_你的密钥"
```

Windows PowerShell 使用：

```powershell
$env:RUNWAYML_API_SECRET="key_你的密钥"
```

官方指出，生产环境不应把密钥硬编码在代码中，而应通过密钥管理工具等方式安全加载。

## 五、验证配置

在项目根目录执行任一脚本。配置成功时，脚本会在任务完成后打印输出链接；若密钥缺失或无效，SDK 会返回认证相关错误。

例如验证文生图：

```bash
python generate.py "a cat sitting on a chair"
```

## 六、安全注意事项

1. 密钥属于项目级资源，而非用户级资源。移除项目成员不会自动撤销该成员创建的密钥访问，必须单独停用密钥。
2. 每次生成都会消耗 credits，实际费用以 Runway 计费页面为准。
3. 生成资源有保留期限，请及时下载保存产出文件。
