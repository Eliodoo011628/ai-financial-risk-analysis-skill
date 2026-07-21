# GitHub Upload Guide

## 方式一：用 GitHub Desktop

1. 打开 GitHub Desktop。
2. 选择 `File -> Add local repository`。
3. 选择本项目文件夹：

```text
C:\Users\33813\Documents\Codex\2026-07-18\xxxx\ai-financial-risk-analysis-skill
```

4. 如果提示不是 Git 仓库，选择 `create a repository`。
5. Repository name 填：

```text
ai-financial-risk-analysis-skill
```

6. 填写 commit message，例如：

```text
Initial commit: AI financial risk analysis skill and Streamlit demo
```

7. 点击 `Publish repository`。

## 方式二：用命令行

在项目目录运行：

```bash
git init
git add .
git commit -m "Initial commit: AI financial risk analysis skill and Streamlit demo"
```

在 GitHub 新建一个空仓库，然后按页面提示添加 remote，例如：

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-financial-risk-analysis-skill.git
git branch -M main
git push -u origin main
```

## 上传前检查

- 不要上传原始敏感数据。
- 不要上传客户资料、账号、API key、内部系统截图。
- 保留脱敏 CSV、Demo、README、Skill 文件即可。
