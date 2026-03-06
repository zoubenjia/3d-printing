#!/usr/bin/env python3
"""
STL 模型分析工具：自动检测固定模型 vs 活动关节模型（print-in-place）
并推荐相应的打印参数。

检测逻辑：
1. 连通分量分析 — 活动模型由多个不相连的部分组成
2. 部件重叠检测 — 活动关节的部件在 XY 投影上互相重叠
3. 间隙分析 — 活动关节部件之间有小间隙（0.1-1mm）
"""
import sys
import numpy as np
from stl import mesh
from collections import deque


def load_mesh(filepath):
    """加载 STL 文件"""
    m = mesh.Mesh.from_file(filepath)
    return m


def find_connected_components(m):
    """
    通过共享顶点找连通分量。
    返回每个三角形所属的分量 ID。
    """
    n_triangles = len(m.vectors)

    # 建立顶点→三角形的索引
    # 将顶点量化到 0.01mm 精度避免浮点问题
    precision = 2  # 小数位
    vert_to_tris = {}
    for i, tri in enumerate(m.vectors):
        for v in tri:
            key = tuple(np.round(v, precision))
            if key not in vert_to_tris:
                vert_to_tris[key] = []
            vert_to_tris[key].append(i)

    # BFS 找连通分量
    component = [-1] * n_triangles
    comp_id = 0

    for start in range(n_triangles):
        if component[start] != -1:
            continue

        queue = deque([start])
        component[start] = comp_id

        while queue:
            tri_idx = queue.popleft()
            # 找所有通过共享顶点相连的三角形
            for v in m.vectors[tri_idx]:
                key = tuple(np.round(v, precision))
                for neighbor in vert_to_tris.get(key, []):
                    if component[neighbor] == -1:
                        component[neighbor] = comp_id
                        queue.append(neighbor)

        comp_id += 1

    return np.array(component), comp_id


def analyze_components(m, components, n_components):
    """分析每个连通分量的边界框"""
    comp_info = []
    for cid in range(n_components):
        mask = components == cid
        tris = m.vectors[mask]
        if len(tris) == 0:
            continue
        verts = tris.reshape(-1, 3)
        mins = verts.min(axis=0)
        maxs = verts.max(axis=0)
        size = maxs - mins
        comp_info.append({
            'id': cid,
            'n_triangles': int(mask.sum()),
            'min': mins,
            'max': maxs,
            'size': size,
            'center': (mins + maxs) / 2,
        })

    # 按三角形数量排序（大→小）
    comp_info.sort(key=lambda c: c['n_triangles'], reverse=True)
    return comp_info


def check_xy_overlap(comp_a, comp_b):
    """检查两个分量在 XY 平面上是否重叠"""
    # X 轴重叠
    x_overlap = comp_a['min'][0] < comp_b['max'][0] and comp_b['min'][0] < comp_a['max'][0]
    # Y 轴重叠
    y_overlap = comp_a['min'][1] < comp_b['max'][1] and comp_b['min'][1] < comp_a['max'][1]
    return x_overlap and y_overlap


def check_z_overlap(comp_a, comp_b):
    """检查两个分量在 Z 轴上是否重叠"""
    return comp_a['min'][2] < comp_b['max'][2] and comp_b['min'][2] < comp_a['max'][2]


def estimate_min_gap(comp_a, comp_b):
    """估算两个分量之间的最小间隙（基于边界框）"""
    gaps = []
    for axis in range(3):
        if comp_a['max'][axis] < comp_b['min'][axis]:
            gaps.append(comp_b['min'][axis] - comp_a['max'][axis])
        elif comp_b['max'][axis] < comp_a['min'][axis]:
            gaps.append(comp_a['min'][axis] - comp_b['max'][axis])
        # 如果重叠则该轴间隙为 0
    return min(gaps) if gaps else 0.0


def analyze_model(filepath):
    """
    分析 STL 模型，返回分析结果和推荐参数。

    返回 dict:
        model_type: "articulated" | "fixed"
        confidence: float (0-1)
        n_components: int
        components: list of component info
        overlapping_pairs: int
        min_gap: float (mm)
        recommended_settings: dict
        reason: str
    """
    m = load_mesh(filepath)
    vecs = m.vectors.reshape(-1, 3)
    total_size = vecs.max(axis=0) - vecs.min(axis=0)

    # 连通分量分析
    components, n_components = find_connected_components(m)
    comp_info = analyze_components(m, components, n_components)

    # 过滤掉极小的碎片（< 1% 三角形数）
    min_tris = max(10, len(m.vectors) * 0.005)
    significant_comps = [c for c in comp_info if c['n_triangles'] >= min_tris]

    # 检查重叠
    overlapping_pairs = 0
    z_overlapping_pairs = 0
    min_gap = float('inf')

    for i in range(len(significant_comps)):
        for j in range(i + 1, len(significant_comps)):
            a, b = significant_comps[i], significant_comps[j]
            xy_ol = check_xy_overlap(a, b)
            z_ol = check_z_overlap(a, b)
            gap = estimate_min_gap(a, b)

            if xy_ol:
                overlapping_pairs += 1
            if z_ol:
                z_overlapping_pairs += 1
            if gap < min_gap:
                min_gap = gap

    if min_gap == float('inf'):
        min_gap = 0.0

    # 判断模型类型
    n_sig = len(significant_comps)

    # 活动关节模型特征：
    # - 多个独立部件 (>= 3，关节模型通常有很多段)
    # - 部件在 XY 上有重叠（嵌套在一起）
    # - 部件间间隙很小（< 1mm）

    is_articulated = False
    confidence = 0.0
    reasons = []

    if n_sig >= 3:
        reasons.append(f"{n_sig} 个独立部件")
        confidence += 0.3
    elif n_sig == 2:
        reasons.append(f"2 个独立部件")
        confidence += 0.1
    else:
        reasons.append("单一实体")

    if overlapping_pairs > 0:
        reasons.append(f"{overlapping_pairs} 对 XY 重叠")
        confidence += 0.3

    if z_overlapping_pairs > 0:
        reasons.append(f"{z_overlapping_pairs} 对 Z 重叠")
        confidence += 0.2

    if 0 < min_gap < 1.0:
        reasons.append(f"最小间隙 {min_gap:.2f}mm")
        confidence += 0.2

    confidence = min(confidence, 1.0)
    is_articulated = confidence >= 0.5

    model_type = "articulated" if is_articulated else "fixed"

    # 推荐参数
    if is_articulated:
        settings = {
            "brim_type": "no_brim",
            "brim_width": "0",
            "elefant_foot_compensation": "0.3",
            "xy_contour_compensation": "-0.15",
            "xy_hole_compensation": "0",
            "nozzle_temperature": "205",
            "nozzle_temperature_initial_layer": "205",
        }
        settings_desc = (
            "活动关节模型：无 brim、象脚补偿 0.3mm、"
            "轮廓缩小 0.15mm、低温 205°C"
        )
    else:
        settings = {
            "brim_type": "outer_only",
            "brim_width": "3",
            "elefant_foot_compensation": "0",
            "xy_contour_compensation": "0",
            "xy_hole_compensation": "0",
            "nozzle_temperature": "220",
            "nozzle_temperature_initial_layer": "220",
        }
        settings_desc = (
            "固定模型：brim 3mm、标准温度 220°C、无补偿"
        )

    return {
        "model_type": model_type,
        "confidence": confidence,
        "n_components": n_sig,
        "total_components": n_components,
        "model_size": total_size,
        "n_triangles": len(m.vectors),
        "overlapping_pairs": overlapping_pairs,
        "z_overlapping_pairs": z_overlapping_pairs,
        "min_gap": min_gap,
        "components": significant_comps,
        "recommended_settings": settings,
        "settings_description": settings_desc,
        "reasons": reasons,
    }


def print_report(result):
    """打印分析报告"""
    print(f"\n{'='*60}")
    print(f"STL 模型分析报告")
    print(f"{'='*60}")

    size = result['model_size']
    print(f"模型尺寸: {size[0]:.1f} x {size[1]:.1f} x {size[2]:.1f} mm")
    print(f"三角面数: {result['n_triangles']}")
    print(f"独立部件: {result['n_components']} 个（总计 {result['total_components']} 个含碎片）")
    print(f"XY 重叠对: {result['overlapping_pairs']}")
    print(f"Z 重叠对: {result['z_overlapping_pairs']}")
    print(f"最小间隙: {result['min_gap']:.2f} mm")

    print(f"\n{'─'*60}")
    model_type_cn = "活动关节模型 (Print-in-Place)" if result['model_type'] == "articulated" else "固定模型"
    print(f"判断结果: {model_type_cn}")
    print(f"置信度: {result['confidence']*100:.0f}%")
    print(f"依据: {', '.join(result['reasons'])}")

    print(f"\n{'─'*60}")
    print(f"推荐参数:")
    print(f"  {result['settings_description']}")
    for k, v in result['recommended_settings'].items():
        print(f"    {k}: {v}")

    # 部件详情
    if result['n_components'] > 1:
        print(f"\n{'─'*60}")
        print(f"部件详情 (前 10 个):")
        for c in result['components'][:10]:
            size = c['size']
            print(f"  #{c['id']}: {c['n_triangles']} 面, "
                  f"{size[0]:.1f}x{size[1]:.1f}x{size[2]:.1f}mm")

    print(f"{'='*60}\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 analyze_stl.py <stl_file>")
        sys.exit(1)

    result = analyze_model(sys.argv[1])
    print_report(result)
