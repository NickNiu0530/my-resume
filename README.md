# 牛楷个人翻译简历网页版 - 维护说明

## 文件结构
```
resume-website/
├── index.html      # 主HTML文件
├── style.css       # 样式文件
├── script.js       # 交互脚本文件
├── images/         # 图片资源文件夹（可选）
└── README.md       # 本说明文档
```

## 如何更新简历内容

### 1. 添加/修改双语文本内容

所有需要支持中英文切换的文本都需要添加 `data-cn` 和 `data-en` 属性。

**示例：**
```html
<h2 class="section-title" data-cn="教育经历" data-en="Education">教育经历</h2>
```

**更新步骤：**
1. 找到需要修改的HTML元素
2. 确保元素有 `data-cn`（中文）和 `data-en`（英文）两个属性
3. 修改对应的属性值
4. 同时更新元素内的默认文本（通常设置为中文）

### 2. 添加新的教育经历

在 `id="education"` 的 section 中添加新的 `.edu-card`：

```html
<div class="edu-card">
    <div class="edu-header">
        <h3 class="edu-school" data-cn="学校名称" data-en="University Name">学校名称</h3>
        <span class="edu-period" data-cn="2024.09-至今" data-en="2024.09-Present">2024.09-至今</span>
    </div>
    <p class="edu-major" data-cn="专业名称" data-en="Major Name">专业名称</p>
    <div class="edu-details">
        <p><span class="detail-label" data-cn="成绩" data-en="GPA">成绩</span><span data-cn="：GPA3.98/4.0" data-en=": GPA 3.98/4.0">：GPA3.98/4.0</span></p>
    </div>
</div>
```

### 3. 添加新的获奖情况

在 `id="awards"` 的 section 中添加新的 `.award-item`：

```html
<div class="award-item award-gold">  <!-- award-gold: 一等奖, award-red: 特等奖, award-silver: 二等奖 -->
    <span class="award-year">2025.02</span>
    <span class="award-text" data-cn="获奖内容" data-en="Award Content">获奖内容</span>
</div>
```

### 4. 添加新的实习经历

在 `id="internship"` 的 section 中添加新的 `.exp-card`：

```html
<div class="exp-card">
    <div class="exp-header">
        <h3 class="exp-company" data-cn="公司名称" data-en="Company Name">公司名称</h3>
        <span class="exp-period" data-cn="2025.06-2026.01" data-en="2025.06-2026.01">2025.06-2026.01</span>
    </div>
    <div class="exp-content">
        <p data-cn="工作内容描述" data-en="Job Description">工作内容描述</p>
    </div>
</div>
```

### 5. 添加新的项目经历

在 `id="projects"` 的 section 中添加新的 `.project-card`：

```html
<div class="project-card">
    <div class="project-header">
        <h3 class="project-title" data-cn="项目名称" data-en="Project Name">项目名称</h3>
        <div class="project-meta">
            <span class="project-period" data-cn="2025.11" data-en="2025.11">2025.11</span>
            <span class="project-role" data-cn="Owner" data-en="Owner">Owner</span>
        </div>
    </div>
    <div class="project-content">
        <p class="project-core" data-cn="核心内容" data-en="Core Content">核心内容</p>
        <p class="project-action" data-cn="行动内容" data-en="Action Content">行动内容</p>
        <p class="project-result" data-cn="项目成果" data-en="Project Result">项目成果</p>
    </div>
</div>
```

### 6. 添加新的翻译经历

在 `id="translation"` 的 section 中，根据类型添加到对应的 `.translation-type`：

**交替传译：**
```html
<div class="translation-item">
    <span class="translation-date">2025.09</span>
    <span class="translation-text" data-cn="翻译内容" data-en="Translation Content">翻译内容</span>
</div>
```

**同声传译：**
添加到 `data-cn="二、同声传译"` 的 `.translation-type` 中。

## 重要提示

1. **所有文本必须同时提供中英文版本**：确保每个需要切换的元素都有 `data-cn` 和 `data-en` 属性
2. **保持格式一致**：新增内容应遵循现有内容的HTML结构和CSS类名
3. **时间格式**：统一使用 `YYYY.MM`、`YYYY.MM-YYYY.MM` 或 `YYYY.MM-至今` 格式
4. **测试双语切换**：添加内容后，务必测试中英文切换功能是否正常

## 功能说明

### 中英文切换
- 点击导航栏右侧的「中文」/「English」按钮即可切换
- 切换状态会保存在浏览器会话中，刷新页面不会重置
- 关闭浏览器后重新打开，恢复默认中文版本

### 一键复制
- 点击电话或邮箱即可复制到剪贴板
- 复制成功后会显示提示信息

### 锚点导航
- 点击导航栏链接可平滑滚动到对应模块
- 当前浏览的模块会在导航栏中高亮显示

### 回到顶部
- 滚动超过300px时，右下角会显示回到顶部按钮
- 点击按钮可平滑滚动回页面顶部

### 响应式设计
- 桌面端：横向导航栏，完整展示所有内容
- 移动端（<768px）：汉堡菜单，优化移动浏览体验

## 浏览器兼容性

支持以下浏览器的最新版本：
- Chrome ≥100
- Edge ≥100
- Firefox ≥98
- Safari ≥15

## 联系方式更新

如需更新联系方式，修改以下位置：
1. 个人信息头图区（`.hero-section`）
2. 底部联系方式区（`.footer`）

确保两处保持一致，且都添加了 `copyable` 类和 `data-copy` 属性。

## 技术栈

- HTML5
- CSS3（Flex/Grid布局）
- JavaScript ES6（原生，无框架）

## 注意事项

- 不要删除或修改 `script.js` 中的核心切换逻辑
- 修改CSS时注意保持响应式设计
- 添加新内容时确保中英文版本都完整
