# 2026年干支日历生成器

这个项目用于生成2026年全年的干支日历ICS文件。

## 功能特点

- 覆盖2026年全年（365天）
- 每天一个全天事件
- 事件标题格式：年干支 月干支 日干支（例如：丙午年 庚寅月 壬申日）
- 每天早上10点提醒

## 环境要求

- Python 3.8.9 或更高版本

## 安装依赖

### 方法1：使用虚拟环境（推荐）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 方法2：直接安装

```bash
pip install git+https://github.com/6tail/tyme4py.git ics
```

## 使用方法

```bash
# 如果使用虚拟环境，先激活
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate  # Windows

# 运行脚本
python generate_calendar.py
```

运行后会生成 `ganzhi_calendar_2026.ics` 文件（约87KB），包含365个事件。

## 导入日历

生成的ICS文件可以导入到以下日历应用中：

- **Google Calendar**: 设置 → 导入和导出 → 选择文件 → 导入
- **Apple Calendar**: 文件 → 导入 → 选择ICS文件
- **Microsoft Outlook**: 文件 → 打开和导出 → 导入/导出 → 导入iCalendar文件
- **其他支持ICS格式的日历应用**

## 示例

生成的日历事件示例：
- 2026-01-01: 乙巳年 戊子月 乙亥日
- 2026-06-15: 丙午年 甲午月 庚申日
- 2026-12-31: 丙午年 庚子月 己卯日

每个事件都会在当天早上10点提醒。

## 依赖库

- [tyme4py](https://github.com/6tail/tyme4py): 用于获取干支信息
- [ics](https://github.com/C4ptainCrunch/ics.py): 用于生成ICS格式的日历文件

## 注意事项

- 提醒时间使用UTC时间，导入到日历应用后会自动转换为本地时区
- 如果需要在其他年份生成日历，可以修改脚本中的年份设置
