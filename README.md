# AI English Coach

我亲手做的第一个完整 AI 项目：一个英语陪练 App。

## 功能
- 酒店 / 机场 / 餐厅三个场景对话
- AI 纠错（中文提示）+ 接话提问
- 教练语音朗读，练听力
- 难度选择、练习总结
- 网页界面，手机浏览器可打开

## 运行
1. 安装依赖：`python -m pip install -r requirements.txt`
2. 在 `.env` 里写 `DEEPSEEK_API_KEY=你的钥匙`
3. 启动：`python -m streamlit run app.py`