# Runway Dev 角色权限说明

本文件用于对照 Runway 官方文档理解项目角色权限。原文页面：https://docs.dev.runwayml.com/usage/organizations-and-roles

成员的添加与移除在 Runway Dev 的 Members 页面完成。邀请成员通过电子邮件地址进行，并需指定角色。邀请的默认角色是 Admin，因此发送前应先行设定。

## 一、三种项目角色

每位成员持有以下三种角色之一，该角色在整个项目范围内生效。

| 角色 | 权限范围 |
| - | - |
| Admin | 全部权限。 |
| Billing admin | credits、付款方式、自动充值与成员管理；不能创建或停用 API Key。 |
| Developer | API Key；不能管理 credits、付款方式、自动充值或成员。 |

## 二、三种角色共有的权限

三种角色都可以使用 Playground、构建 Model Router，以及读取用量与请求历史。

在 Manage → Connections 下关联 Runway web app 工作区，需要 Admin 或 Billing admin 角色。

## 三、所有者

创建项目的人被列为该项目的所有者。所有者拥有与 Admin 相同的权限，并且不能被赋予其他角色、不能被移除，也不能自行退出项目。

## 四、角色变更与成员移除

Admins 与 Billing admins 可以在 Members 页面更改成员角色，包括更改自己的角色：打开该成员所在行的菜单并选择 Edit role。

Admins 与 Billing admins 可以通过同一菜单在 Members 页面移除成员。任何成员都可以自行退出项目。

## 五、与 API Key 相关的注意事项

从项目中移除某位成员，并不会撤销该成员的 API Key 访问权。由于密钥属于项目级资源而非用户级资源，必须单独停用相关密钥，才能完全切断访问。

这条规则与本仓库 `CREDENTIALS.md` 中“密钥仅显示一次、遗失后需停用重建”的说明相互关联：管理密钥需要 Admin 或 Developer 角色，Billing admin 不具备该权限。

## 六、界面提示

当当前角色无权执行某项操作时，对应控件会显示为灰色，并附注应向谁申请权限。
