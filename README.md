# PyQt TDesign 样式库

基于 TDesign 设计系统的 PyQt 样式库，提供现代、美观、一致的 UI 组件。

## 特性

- 基于 TDesign 设计系统的现代 UI 风格
- 完整的组件样式支持
- 主题切换系统
- 自定义主题支持
- 组件封装类，使用更加便捷

## 安装

```bash
pip install pyqt-tdesign
```

## 快速开始

### 基本用法

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton
import pyqt_tdesign

app = QApplication(sys.argv)

# 应用 TDesign 样式
pyqt_tdesign.apply_tdesign_style(app)

# 创建窗口和组件
window = QMainWindow()
central_widget = QWidget()
layout = QVBoxLayout(central_widget)

button = QPushButton("TDesign 按钮")
layout.addWidget(button)

window.setCentralWidget(central_widget)
window.setWindowTitle("PyQt TDesign 示例")
window.resize(400, 300)
window.show()

sys.exit(app.exec_())
```

### 使用封装组件

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
import pyqt_tdesign
from pyqt_tdesign import TButton, TLabel, TLineEdit

app = QApplication(sys.argv)

# 应用 TDesign 样式
pyqt_tdesign.apply_tdesign_style(app)

# 创建窗口和组件
window = QMainWindow()
central_widget = QWidget()
layout = QVBoxLayout(central_widget)

# 使用 TDesign 封装组件
title = TLabel("TDesign 组件示例", variant="title")
layout.addWidget(title)

input_field = TLineEdit("输入内容")
layout.addWidget(input_field)

primary_button = TButton("主要按钮", variant="primary")
layout.addWidget(primary_button)

secondary_button = TButton("次要按钮", variant="secondary")
layout.addWidget(secondary_button)

window.setCentralWidget(central_widget)
window.setWindowTitle("PyQt TDesign 组件示例")
window.resize(400, 300)
window.show()

sys.exit(app.exec_())
```

### 主题切换

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLabel
import pyqt_tdesign
from pyqt_tdesign import TButton

app = QApplication(sys.argv)

# 应用 TDesign 样式
pyqt_tdesign.apply_tdesign_style(app)

# 获取主题管理器
theme_manager = pyqt_tdesign.get_theme_manager()

# 创建窗口和组件
window = QMainWindow()
central_widget = QWidget()
layout = QVBoxLayout(central_widget)

# 主题选择
theme_layout = QHBoxLayout()
theme_layout.addWidget(QLabel("选择主题:"))

theme_combo = QComboBox()
theme_combo.addItems(theme_manager.get_available_themes())
theme_layout.addWidget(theme_combo)

# 主题切换函数
def on_theme_changed(theme_name):
    theme_manager.apply_theme(app, theme_name)

theme_combo.currentTextChanged.connect(on_theme_changed)
layout.addLayout(theme_layout)

# 添加一些组件
button = TButton("TDesign 按钮")
layout.addWidget(button)

window.setCentralWidget(central_widget)
window.setWindowTitle("PyQt TDesign 主题切换示例")
window.resize(400, 300)
window.show()

sys.exit(app.exec_())
```

## 组件列表

### 基础组件

- `TButton` - 按钮
- `TLabel` - 标签
- `TLineEdit` - 单行输入框
- `TTextEdit` - 多行输入框
- `TPlainTextEdit` - 纯文本输入框

### 表单组件

- `TCheckBox` - 复选框
- `TRadioButton` - 单选按钮
- `TComboBox` - 下拉选择框
- `TSpinBox` - 数字输入框
- `TDoubleSpinBox` - 浮点数输入框
- `TSlider` - 滑块
- `TProgressBar` - 进度条

### 容器组件

- `TTabWidget` - 标签页
- `TGroupBox` - 分组框
- `TFrame` - 框架
- `TScrollArea` - 滚动区域
- `TSplitter` - 分割器

## 示例

查看 `examples` 目录中的示例代码：

- `basic_demo.py` - 基本用法示例
- `components_demo.py` - 组件示例
- `theme_demo.py` - 主题切换示例

## 许可证

MIT