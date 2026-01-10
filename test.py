import yaml
from typing import List, Dict, Any

class UnityYAMLDumper(yaml.SafeDumper):
    pass


# 自定义 representer：根据字典内容判断是否使用行内格式
original_represent_dict = UnityYAMLDumper.represent_dict

def represent_dict_with_flow(dumper, data):
    # 如果字典仅包含 x/y 或 fileID/guid/type 等键，则使用行内格式
    if set(data.keys()) <= {'x', 'y'} or set(data.keys()) <= {'fileID', 'guid', 'type'}:
        return dumper.represent_mapping('tag:yaml.org,2002:map', data.items(), flow_style=True)
    return original_represent_dict(dumper, data)


UnityYAMLDumper.add_representer(dict, represent_dict_with_flow)


def represent_empty_string(dumper, data):
    """将空字符串表示为无引号的空值"""
    if data == "":
        return dumper.represent_scalar('tag:yaml.org,2002:null', '')
    return dumper.represent_scalar('tag:yaml.org,2002:str', data)


UnityYAMLDumper.add_representer(str, represent_empty_string)


def generate_unity_so(soData: Dict[str, Any], file_name: str, script_guid) -> None:
    so_dict = {
        "m_ObjectHideFlags": 0,
        "m_CorrespondingSourceObject": {"fileID": 0},
        "m_PrefabInstance": {"fileID": 0},
        "m_PrefabAsset": {"fileID": 0},
        "m_GameObject": {"fileID": 0},
        "m_Enabled": 1,
        "m_EditorHideFlags": 0,
        "m_Script": {
            "fileID": 11500000,
            "guid": script_guid,
            "type": 3
        },
        "m_Name": file_name,
        "m_EditorClassIdentifier": "",
    }

    so_dict.update(soData)

    unity_object = {
        "MonoBehaviour": so_dict
    }
    output_path = f"{file_name}.asset"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("%YAML 1.1\n")
        f.write("%TAG !u! tag:unity3d.com,2011:\n")
        f.write("--- !u!114 &11400000\n")

        yaml_content = yaml.dump(
            unity_object,
            Dumper=UnityYAMLDumper,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False
        )

        f.write(yaml_content)


if __name__ == "__main__":
    so_data = {
        "items": {
            "key": "task",
            "children": ["new_task"],
            "name": "任务",
            "position": (252, -112)
        }
    }
    generate_unity_so(so_data, "test", "10f277750c764b67a18ab9a0b711a823")
    print("✓ 已生成")
