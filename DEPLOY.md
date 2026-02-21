# 部署到 GitHub Pages

按以下步骤将简历部署上线，面试官可通过链接访问。

## 1. 推送代码到 GitHub

在终端执行：

```bash
cd /Users/niukai/resume-website

git init
git add .
git commit -m "Deploy resume"
git branch -M main
git remote remove origin 2>/dev/null
git remote add origin https://github.com/NickNiu0530/my-resume.git
git push -u origin main
```

推送时密码处填写 **Personal Access Token**（非 GitHub 登录密码）。

## 2. 开启 GitHub Pages

1. 打开 https://github.com/NickNiu0530/my-resume  
2. 点击 **Settings** → 左侧 **Pages**  
3. **Source** 选择 **Deploy from a branch**  
4. **Branch** 选 `main`，**Folder** 选 `/ (root)`  
5. 点击 **Save**

## 3. 访问链接

部署完成后（约 1–2 分钟）：

**https://nickniu0530.github.io/my-resume/**

将该链接发给面试官即可。
