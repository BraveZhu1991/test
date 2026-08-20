# 智能教学平台

一个基于 Flask + HTML/CSS/JavaScript 的智能教学平台应用。

## 功能特点

### 学生功能
- 📖 查看课程列表
- 📝 提交作业
- 📊 查看成绩

### 教师功能
- 👨‍🏫 查看所有课程
- 📋 查看学生作业提交
- ✏️ 在线评分

## 项目结构

```
smart-teaching-platform/
├── backend/
│   ├── app.py              # Flask 后端应用
│   └── requirements.txt    # Python 依赖
└── frontend/
    └── index.html          # 前端界面
```

## 快速开始

### 1. 安装后端依赖

```bash
cd smart-teaching-platform/backend
pip install -r requirements.txt
```

### 2. 启动后端服务

```bash
python app.py
```

后端服务将在 http://localhost:5000 启动

### 3. 打开前端页面

在浏览器中打开 `frontend/index.html` 文件，或使用本地服务器：

```bash
# 使用 Python 简单 HTTP 服务器
cd smart-teaching-platform/frontend
python -m http.server 8080
```

然后访问 http://localhost:8080

## 测试账号

- **教师账号**: teacher1 / 123
- **学生账号**: student1 / 123

## API 接口

| 接口 | 方法 | 说明 |
|------|------|------|
| /api/login | POST | 用户登录 |
| /api/courses | GET | 获取课程列表 |
| /api/assignments | GET | 获取作业列表 |
| /api/submit_assignment | POST | 提交作业 |
| /api/grade_assignment | POST | 评分作业 |

## 技术栈

- **后端**: Flask, Flask-CORS
- **前端**: HTML5, CSS3, JavaScript (原生)
- **数据存储**: 内存模拟（可扩展为数据库）

## 扩展建议

1. 添加数据库支持（SQLite/MySQL/PostgreSQL）
2. 实现用户注册功能
3. 添加课程视频播放
4. 实现在线考试系统
5. 添加学习进度追踪
6. 集成 AI 智能推荐学习内容
