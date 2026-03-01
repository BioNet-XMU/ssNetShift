import h5py
import numpy as np

def read_matlab_struct(file_path):
    """读取 MATLAB v7.3 文件中的所有结构体数据"""
    data = {}
    with h5py.File(file_path, 'r') as f:  # f 是文件对象
        for key in f.keys():
            if key == '#refs#':
                continue  # 跳过引用组
            item = f[key]
            if isinstance(item, h5py.Group):
                data[key] = _parse_hdf5_group(f, item)  # 传递 f 到子函数
            else:
                data[key] = item[()]
    if len(data.keys())==1:
        data = data[list(data.keys())[0]]
    return data

def _parse_hdf5_group(f, group):  # 添加 f 参数
    """解析 HDF5 Group（对应 MATLAB 结构体或单元格）"""
    parsed = {}
    for sub_key in group.keys():
        sub_item = group[sub_key]
        if isinstance(sub_item, h5py.Reference):
            # 处理引用指向的对象
            ref_obj = f[sub_item]  # 使用传入的 f
            if isinstance(ref_obj, h5py.Group):
                parsed[sub_key] = _parse_hdf5_group(f, ref_obj)
            else:
                parsed[sub_key] = ref_obj[()]
        elif isinstance(sub_item, h5py.Dataset):
            parsed[sub_key] = _convert_dataset(f, sub_item)  # 传递 f 到 _convert_dataset
        elif isinstance(sub_item, h5py.Group):
            parsed[sub_key] = _parse_hdf5_group(f, sub_item)
    return parsed

def _convert_dataset(f, dataset):  # 添加 f 参数
    """转换 HDF5 Dataset 到 Python 类型"""
    data = dataset[()]
    if isinstance(data, np.ndarray):
        if data.dtype == "object":
            # MATLAB 单元格数组：递归解析每个引用
            return [_convert_dataset(f, f[ref]) for ref in data.flatten()]  # 使用传入的 f
        elif data.dtype.kind == 'S':
            # 字符数组转字符串
            return bytes(data).decode('utf-8').strip()
    return data