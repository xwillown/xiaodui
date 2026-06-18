# 看中小队 HTML/CSS 原型 QA

## 本次检查

- 检查范围：`kanzhong-standard-mobile-suite` 下全部 HTML 页面，额外覆盖 `rule-detail.html?rule=1` 到 `rule-detail.html?rule=6`。
- 视口宽度：390px、800px。
- 检查项：横向溢出、坏图、800px 宽屏下手机页面最大宽度约束。

## 结果

- 横向溢出：通过。
- 图片资源：通过，无坏图。
- 手机端最大宽度：通过，页面居中展示。
- 关键交互：首页纪念品弹窗已跳转 `souvenir-claim.html`；规则列表每条已跳转对应 `rule-detail.html?rule=n`。

## 备注

- `我的` 页面仍使用确认版本：`../kanzhong-redesigned-pages/04-mine-v2/design-source.html`。
- 底部菜单继续链接到该确认版本，不改其视觉结构。
