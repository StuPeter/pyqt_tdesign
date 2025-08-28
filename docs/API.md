# PyQt TDesign API 文档

本文档提供了 PyQt TDesign 样式库的详细 API 说明，包括样式系统、组件封装和主题管理等功能。

## 目录

- [安装](#安装)
- [快速开始](#快速开始)
- [样式系统](#样式系统)
  - [变量系统](#变量系统)
  - [QSS 模板](#qss-模板)
- [样式管理器](#样式管理器)
  - [应用样式](#应用样式)
  - [主题切换](#主题切换)
- [组件封装](#组件封装)
  - [基础组件](#基础组件)
  - [表单组件](#表单组件)
  - [容器组件](#容器组件)
- [示例](#示例)

## 安装

### 使用 pip 安装

```bash
pip install pyqt-tdesign
```

### 从源码安装

```bash
git clone https://github.com/StuPeter/pyqt_tdesign.git
cd pyqt-tdesign
pip install -e .
```

## 快速开始

以下是一个简单的示例，展示如何在 PyQt 应用中使用 TDesign 样式：

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
from pyqt_tdesign import apply_tdesign_style
from pyqt_tdesign.components import TButton, TLabel, TLineEdit

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Example")
        self.resize(800, 600)
        
        # 应用 TDesign 样式
        apply_tdesign_style()
        
        # 创建中央部件
        central_widget = QWidget()
        layout = QVBoxLayout()
        
        # 添加 TDesign 组件
        layout.addWidget(TLabel("欢迎使用 PyQt TDesign", variant="heading"))
        layout.addWidget(TLineEdit(placeholder_text="请输入内容..."))
        layout.addWidget(TButton("确认"))
        
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
```

## 样式系统

### 变量系统

PyQt TDesign 使用变量系统来管理样式，这些变量定义在 `variables.py` 文件中。

#### 颜色变量

```python
# 主要颜色
LIGHT_THEME = {
    "brand_color": "#0052d9",              # 品牌色
    "brand_color_hover": "#266fe8",         # 品牌色悬停
    "brand_color_active": "#0034b5",        # 品牌色激活
    "brand_color_focus": "#3c7eff",         # 品牌色焦点
    "brand_color_disabled": "#94bfff",      # 品牌色禁用
    "brand_color_light": "#ecf2fe",         # 品牌色轻量
    
    # 功能色
    "success_color": "#00a870",             # 成功色
    "warning_color": "#ed7b2f",             # 警告色
    "error_color": "#e34d59",               # 错误色
    
    # 文本颜色
    "text_color_primary": "#0a1633",        # 主要文本
    "text_color_secondary": "#444a57",      # 次要文本
    "text_color_placeholder": "#9ca3af",    # 占位符文本
    "text_color_disabled": "#c0c4cc",       # 禁用文本
    
    # 边框颜色
    "border_color": "#dcdfe6",              # 边框
    "border_color_hover": "#c0c4cc",        # 边框悬停
    "border_color_focus": "#0052d9",        # 边框焦点
    
    # 背景颜色
    "bg_color": "#ffffff",                  # 背景
    "bg_color_hover": "#f5f5f5",            # 背景悬停
    "bg_color_active": "#e9e9e9",           # 背景激活
    "bg_color_disabled": "#f5f7fa",         # 背景禁用
}

# 暗色主题
DARK_THEME = {
    "brand_color": "#5e7ce0",               # 品牌色
    "brand_color_hover": "#7694f5",         # 品牌色悬停
    "brand_color_active": "#526ecc",        # 品牌色激活
    "brand_color_focus": "#344899",         # 品牌色焦点
    "brand_color_disabled": "#344899",      # 品牌色禁用
    "brand_color_light": "#1f2329",         # 品牌色轻量
    
    # 功能色
    "success_color": "#00a870",             # 成功色
    "warning_color": "#ed7b2f",             # 警告色
    "error_color": "#e34d59",               # 错误色
    
    # 文本颜色
    "text_color_primary": "#e5eaf3",        # 主要文本
    "text_color_secondary": "#9ca3af",      # 次要文本
    "text_color_placeholder": "#6c7078",    # 占位符文本
    "text_color_disabled": "#4a4b4e",       # 禁用文本
    
    # 边框颜色
    "border_color": "#4a4b4e",              # 边框
    "border_color_hover": "#6c7078",        # 边框悬停
    "border_color_focus": "#5e7ce0",        # 边框焦点
    
    # 背景颜色
    "bg_color": "#1f2329",                  # 背景
    "bg_color_hover": "#2c2e33",            # 背景悬停
    "bg_color_active": "#363a43",           # 背景激活
    "bg_color_disabled": "#1a1a1a",         # 背景禁用
}
```

#### 尺寸变量

```python
# 字体
"font_family": "Microsoft YaHei, Arial, sans-serif",  # 字体族
"font_size_small": "12px",                            # 小号字体
"font_size_medium": "14px",                           # 中号字体
"font_size_large": "16px",                            # 大号字体

# 间距
"spacing_small": "4px",                               # 小间距
"spacing_medium": "8px",                              # 中间距
"spacing_large": "16px",                              # 大间距

# 圆角
"border_radius_small": "2px",                         # 小圆角
"border_radius_medium": "4px",                        # 中圆角
"border_radius_large": "8px",                         # 大圆角
"border_radius_circle": "50%",                        # 圆形

# 阴影
"shadow_light": "0 1px 2px rgba(0, 0, 0, 0.05)",      # 轻阴影
"shadow_medium": "0 2px 4px rgba(0, 0, 0, 0.1)",      # 中阴影
"shadow_large": "0 4px 8px rgba(0, 0, 0, 0.15)",      # 大阴影
```

### QSS 模板

PyQt TDesign 使用 QSS 模板来定义组件样式，这些模板定义在 `styles` 目录下的 QSS 文件中。

#### 基础样式 (base.qss)

```css
/* 基础样式 */
* {
    font-family: ${font_family};
    font-size: ${font_size_medium};
    color: ${text_color_primary};
}

QWidget {
    background-color: ${bg_color};
}
```

#### 按钮样式 (button.qss)

```css
/* 按钮样式 */
QPushButton {
    background-color: ${brand_color};
    color: white;
    border: none;
    border-radius: ${border_radius_medium};
    padding: 8px 16px;
    min-height: 32px;
    min-width: 80px;
}

QPushButton:hover {
    background-color: ${brand_color_hover};
}

QPushButton:pressed {
    background-color: ${brand_color_active};
}

QPushButton:disabled {
    background-color: ${brand_color_disabled};
    color: ${text_color_disabled};
}

/* 次要按钮 */
QPushButton[flat="true"] {
    background-color: transparent;
    color: ${brand_color};
    border: 1px solid ${brand_color};
}

QPushButton[flat="true"]:hover {
    background-color: ${brand_color_light};
    border-color: ${brand_color_hover};
    color: ${brand_color_hover};
}

QPushButton[flat="true"]:pressed {
    background-color: ${brand_color_light};
    border-color: ${brand_color_active};
    color: ${brand_color_active};
}

/* 文本按钮 */
QPushButton[text="true"] {
    background-color: transparent;
    color: ${brand_color};
    border: none;
}

QPushButton[text="true"]:hover {
    color: ${brand_color_hover};
}

QPushButton[text="true"]:pressed {
    color: ${brand_color_active};
}
```

## 样式管理器

样式管理器负责加载和应用样式，以及管理主题切换。

### 应用样式

```python
from pyqt_tdesign import apply_tdesign_style

# 应用默认样式（亮色主题）
apply_tdesign_style()

# 应用指定主题
apply_tdesign_style(theme="dark")
```

### 主题切换

```python
from pyqt_tdesign import get_theme_manager

# 获取主题管理器
theme_manager = get_theme_manager()

# 切换到亮色主题
theme_manager.apply_theme("light")

# 切换到暗色主题
theme_manager.apply_theme("dark")

# 应用自定义主题
custom_theme = {
    "brand_color": "#ff0000",
    "brand_color_hover": "#ff3333",
    # 其他变量...
}
theme_manager.apply_theme("custom", custom_theme)
```

## 组件封装

PyQt TDesign 提供了一系列封装好的组件，这些组件自动应用了 TDesign 样式。

### 基础组件

#### TButton

```python
from pyqt_tdesign.components import TButton

# 创建主要按钮
primary_btn = TButton("主要按钮")

# 创建次要按钮
secondary_btn = TButton("次要按钮", variant="secondary")

# 创建文本按钮
text_btn = TButton("文本按钮", variant="text")

# 创建不同尺寸的按钮
small_btn = TButton("小按钮", size="small")
medium_btn = TButton("中按钮")  # 默认为 medium
large_btn = TButton("大按钮", size="large")

# 创建不同类型的按钮
success_btn = TButton("成功", type="success")
warning_btn = TButton("警告", type="warning")
danger_btn = TButton("危险", type="danger")
```

#### TLabel

```python
from pyqt_tdesign.components import TLabel

# 创建普通标签
label = TLabel("普通文本")

# 创建标题标签
heading = TLabel("标题文本", variant="heading")

# 创建副标题标签
subheading = TLabel("副标题文本", variant="subheading")

# 创建说明文本标签
caption = TLabel("说明文本", variant="caption")
```

#### TLineEdit

```python
from pyqt_tdesign.components import TLineEdit

# 创建普通输入框
input1 = TLineEdit(placeholder_text="请输入...")

# 创建不同状态的输入框
success_input = TLineEdit(placeholder_text="成功状态", status="success")
warning_input = TLineEdit(placeholder_text="警告状态", status="warning")
error_input = TLineEdit(placeholder_text="错误状态", status="error")

# 创建不同尺寸的输入框
small_input = TLineEdit(placeholder_text="小输入框", size="small")
medium_input = TLineEdit(placeholder_text="中输入框")  # 默认为 medium
large_input = TLineEdit(placeholder_text="大输入框", size="large")
```

### 表单组件

#### TCheckBox

```python
from pyqt_tdesign.components import TCheckBox

# 创建复选框
checkbox = TCheckBox("选项")

# 创建选中的复选框
checked_checkbox = TCheckBox("选中选项")
checked_checkbox.setChecked(True)

# 创建不同尺寸的复选框
small_checkbox = TCheckBox("小选项", size="small")
medium_checkbox = TCheckBox("中选项")  # 默认为 medium
large_checkbox = TCheckBox("大选项", size="large")
```

#### TRadioButton

```python
from pyqt_tdesign.components import TRadioButton

# 创建单选按钮
radio1 = TRadioButton("选项 1")
radio2 = TRadioButton("选项 2")

# 创建选中的单选按钮
radio1.setChecked(True)

# 创建不同尺寸的单选按钮
small_radio = TRadioButton("小选项", size="small")
medium_radio = TRadioButton("中选项")  # 默认为 medium
large_radio = TRadioButton("大选项", size="large")
```

#### TComboBox

```python
from pyqt_tdesign.components import TComboBox

# 创建下拉框
combo = TComboBox()
combo.addItems(["选项 1", "选项 2", "选项 3"])

# 创建不同状态的下拉框
success_combo = TComboBox(status="success")
success_combo.addItems(["成功选项 1", "成功选项 2"])

warning_combo = TComboBox(status="warning")
warning_combo.addItems(["警告选项 1", "警告选项 2"])

error_combo = TComboBox(status="error")
error_combo.addItems(["错误选项 1", "错误选项 2"])

# 创建不同尺寸的下拉框
small_combo = TComboBox(size="small")
small_combo.addItems(["小选项 1", "小选项 2"])

medium_combo = TComboBox()  # 默认为 medium
medium_combo.addItems(["中选项 1", "中选项 2"])

large_combo = TComboBox(size="large")
large_combo.addItems(["大选项 1", "大选项 2"])
```

### 容器组件

容器组件的样式通过设置 QSS 属性来实现，例如：

```python
from PyQt5.QtWidgets import QTabWidget, QFrame, QGroupBox

# 创建卡片式标签页
card_tabs = QTabWidget()
card_tabs.setProperty("variant", "card")

# 创建线条式标签页
line_tabs = QTabWidget()
line_tabs.setProperty("variant", "line")

# 创建卡片式框架
card_frame = QFrame()
card_frame.setProperty("variant", "card")

# 创建凹陷式框架
well_frame = QFrame()
well_frame.setProperty("variant", "well")

# 创建卡片式分组框
card_groupbox = QGroupBox("分组框")
card_groupbox.setProperty("variant", "card")
```

## 示例

PyQt TDesign 提供了多个示例来展示如何使用样式库：

- `examples/basic_demo.py`: 展示基本控件的样式
- `examples/components_demo.py`: 展示封装组件的用法
- `examples/theme_demo.py`: 展示主题切换功能
- `examples/showcase.py`: 综合展示所有组件和样式

运行示例：

```bash
python -m examples.showcase