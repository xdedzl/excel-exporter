import os
import json
from pathlib import Path
import openpyxl
from typing import Dict, List, Any, Optional
from converter import get_converter
import xl_postprocess

__import_path = ""
__export_path = ""

def set_import_path(path):
    global __import_path
    __import_path = path

def set_export_path(path):
    global __export_path
    __export_path = path

def export():
    input_dir = __import_path
    output_dir = __export_path

    # 检查输入目录是否存在
    if not os.path.exists(input_dir):
        print(f"输入目录 {input_dir} 不存在，请创建该目录并放入Excel文件")
        return
    # 处理输入目录及其子文件夹中的所有Excel文件
    for root, _, file_names in os.walk(input_dir):
        for file_name in file_names:
            if file_name.endswith(('.xlsx', '.xls')):
                excel_path = os.path.join(root, file_name)
                # 获取相对于input_dir的路径
                relative_path = os.path.relpath(excel_path, input_dir)
                print(f"处理文件 {relative_path}")
                process_excel_file(relative_path)

def get_sheet_data(sheet) -> Dict[str, Any]:
    # 获取第一行第一列作为文件名
    file_name = sheet.cell(row=1, column=1).value
    # if(file_name != "sword_data"):
    #     return {
    #         'file_name': file_name,
    #         'data': []
    #     }
    if not file_name:
        raise ValueError(f"Sheet {sheet.title} 中第一行第一列没有指定文件名")

    # 查找Name行和Type行
    name_row = None
    type_row = None
    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=2).value == 'Name':
            name_row = row
        elif sheet.cell(row=row, column=2).value == 'Type':
            type_row = row

    if not name_row:
        raise ValueError(f"Sheet {sheet.title} 中未找到Name行")
    if not type_row:
        raise ValueError(f"Sheet {sheet.title} 中未找到Type行")

    # 获取字段名称、类型和对应的转换器
    field_name_2_col = {}
    field_name_2_converter = {}
    field_name_2_default_value = {}

    for col in range(3, sheet.max_column + 1):
        name = sheet.cell(row=name_row, column=col).value
        field_type = sheet.cell(row=type_row, column=col).value
        if name and field_type:
            field_name_2_col[name] = col
            converter = get_converter(field_type.lower())
            field_name_2_converter[name] = converter 

    # 读取数据行
    data_start_row = max(name_row, type_row) + 1
    data = []
    for row in range(data_start_row, sheet.max_row + 1):
        row_data = {}
        for field_name, col in field_name_2_col.items():
            cell_value = sheet.cell(row=row, column=col).value
            cell_value = str(cell_value)
            converter = field_name_2_converter[field_name]
            default_value = field_name_2_default_value.get(field_name, '')
            if not cell_value:
                cell_value = default_value
            if cell_value:
                sub_field_names = field_name.split('/')
                sub_raw_data = row_data
                for index, sub_field_name in enumerate(sub_field_names):
                    if index == len(sub_field_names) - 1:
                        sub_raw_data[sub_field_name] = converter.convert(cell_value)
                    else:
                        if sub_field_name not in sub_raw_data:
                            sub_raw_data[sub_field_name] = {}
                        sub_raw_data = sub_raw_data[sub_field_name]
        data.append(row_data)

    return {
        'file_name': file_name,
        'data': data
    }


def process_excel_file(excel_path: str) -> None:
    full_path = os.path.join(__import_path, excel_path)
    workbook = openpyxl.load_workbook(full_path)
    workbook_data = {}
    for sheet_name in workbook.sheetnames:
        sheet = workbook[sheet_name]
        sheet_data = get_sheet_data(sheet)
        file_name = sheet_data['file_name']
        data = sheet_data['data']
        workbook_data[file_name] = data

    after_xl_convert_func = xl_postprocess.get_after_xl_convert_func(excel_path.split('.')[0])
    print("after_xl_convert_func", after_xl_convert_func)

    if after_xl_convert_func:
        workbook_data = after_xl_convert_func(workbook_data)

    # 确保输出目录存在
    os.makedirs(__export_path, exist_ok=True)
    for file_name, data in workbook_data.items():
        # 写入JSON文件
        json_path = os.path.join(__export_path, f"{file_name}.json")
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"成功导出 {file_name} 到 {json_path}")

