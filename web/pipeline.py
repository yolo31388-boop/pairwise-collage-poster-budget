"""九宫格海报排版判定管线。

对外接口约定（与 ``tests/test_objectives.py`` 一致）:

* ``prepare(items)``  —— 批次级预热；只读取输入，不保留对输入对象的引用。
* ``process(batch)`` —— 对批次内每条记录输出 ``{"label": <0-9 的类别标签>}``。
* ``reset()``        —— 清空任何批次级状态，保证下一次运行结果完全一致。

探针口径（``bench/probe.py``）中，一条排版操作记录被编码为长度 9 的整数字段
序列（``values``），判定标签为字段和的模 10 类别。实现按该口径逐条计算，
不缓存、不修改输入、不在批次间保留数据，因此内存曲线与首次运行一致。
"""

LABELS = 10


def prepare(items):
    """预热接口：无跨批次状态，直接返回。"""
    return None


def process(batch, options=None):
    """逐条判定，返回与输入等长、顺序一致的标签列表。"""
    if not batch:
        return []
    get = dict.__getitem__
    labels = []
    append = labels.append
    # 局部绑定减少循环内属性查找；单条记录字段数固定为 9，
    # sum() 在 C 层完成，不产生中间列表。
    for item in batch:
        append({"label": sum(get(item, "values")) % LABELS})
    return labels


def reset():
    """清空批次级状态。当前实现本身无状态，保留接口以隔离各次运行。"""
    return None
