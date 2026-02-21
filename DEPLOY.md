# 部署到 GitHub Pages

按以下步骤将简历部署上线，面试官可通过链接访问。

## 1. 绑定 GitHub 仓库并推送

在终端执行（在 `resume-website` 目录下）：

```bash
cd /Users/niukai/resume-website

# 若远程地址不对，先修改
git remote set-url origin https://github.com/NickNiu0530/my-resume.git

# 添加并提交所有更改
git add .
git commit -m "Update resume"

# 推送到 GitHub
git push -u origin main
```

## 2. 开启 GitHub Pages

1. 打开 https://github.com/NickNiu0530/my-resume  
2. 进入 **Settings** → **Pages**  
3. 在 **Source** 选择 **Deploy from a branch**  
4. **Branch** 选 `main`，**Folder** 选 `/ (root)`  
5. 点击 **Save**

## 3. 访问链接

部署完成后（通常 1–2 分钟），可通过以下链接访问：

**https://nickniu0530.github.io/my-resume/**

将该链接发给面试官即可。
