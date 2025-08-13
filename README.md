# Excel 导表工具

将Excel文件中的多个sheet转换为JSON文件的工具。

## 功能特点

1. 支持处理多个Excel文件
2. 每个Excel文件中的每个sheet会导出为单独的JSON文件
3. 支持多种数据类型转换：bool、int、float、list
4. 可以自定义输入和输出文件夹路径

## Excel格式要求

1. 每个sheet的第一行第一列必须是输出JSON文件的名称
2. 必须包含`Name`行和`Type`行，用于指定字段名称和数据类型
3. 数据类型支持：`bool`、`int`、`float`、`list`（list格式为逗号分隔的字符串）

## 安装依赖

```bash
# 使用uv包管理器安装依赖
uv install

# 或者使用pip
pip install -r requirements.txt
```

## 使用方法

1. 在项目根目录创建`input`文件夹，并放入Excel文件
2. 运行脚本

```bash
# 使用默认输入和输出目录
python main.py

# 自定义输入和输出目录
python main.py --input your_input_dir --output your_output_dir
```

## 示例

假设有一个Excel文件`data.xlsx`，其中包含一个sheet：

| 字段说明 | 等级 | 伤害 | 暴击率 | 暴击倍率 | 移动速度 |
|---------|------|------|--------|----------|----------|
| Name    | id   | damage | critRate | critMultiplier | speed |
| Type    | int  | float | float    | float         | float |
|         | 1    | 8     | 0        | 1             | 5     |
|         | 2    | 8     | 0        | 1             | 5     |
|         | ...  | ...   | ...      | ...           | ...   |

第一行第一列为`missile_data`，则会生成`missile_data.json`文件，内容如下：

```json
[
  {
    "id": 1,
    "damage": 8.0,
    "critRate": 0.0,
    "critMultiplier": 1.0,
    "speed": 5.0
  },
  {
    "id": 2,
    "damage": 8.0,
    "critRate": 0.0,
    "critMultiplier": 1.0,
    "speed": 5.0
  },
  ...
]
```

## 注意事项

1. 确保Excel文件格式正确，特别是`Name`行和`Type`行的位置
2. 对于`list`类型，确保单元格中的数据是逗号分隔的字符串
3. 如果遇到编码问题，可以尝试修改`json.dump`中的`ensure_ascii`参数