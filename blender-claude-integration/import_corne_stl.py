"""
导入 Corne 键盘 STL 模型到 Blender
"""

import bpy
import os

def import_stl_files():
    """导入所有 Corne 键盘 STL 文件"""
    
    # STL 文件路径
    stl_files = [
        "/Users/zoubenjia/Downloads/06-Temp/corne手托底.stl",
        "/Users/zoubenjia/Downloads/06-Temp/corne手托盖子.stl",
        "/Users/zoubenjia/Downloads/06-Temp/corne倾斜.stl",
        "/Users/zoubenjia/Downloads/06-Temp/新corne带支撑架外壳.stl",
        "/Users/zoubenjia/Downloads/06-Temp/corne_flat.stl",
        "/Users/zoubenjia/Downloads/06-Temp/corne-low-profile-plate-neck.stl"
    ]
    
    # 清空场景
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # 导入每个 STL 文件
    offset_x = 0
    for stl_path in stl_files:
        if os.path.exists(stl_path):
            try:
                # 导入 STL
                bpy.ops.import_mesh.stl(filepath=stl_path)
                
                # 获取导入的对象
                imported_obj = bpy.context.selected_objects[0]
                
                # 设置名称
                file_name = os.path.basename(stl_path).replace('.stl', '')
                imported_obj.name = file_name
                
                # 排列位置（避免重叠）
                imported_obj.location.x = offset_x
                offset_x += 150  # 键盘大约 150mm 宽
                
                print(f"✅ 导入: {file_name}")
                
            except Exception as e:
                print(f"❌ 无法导入 {stl_path}: {e}")
        else:
            print(f"⚠️  文件不存在: {stl_path}")
    
    # 调整视图
    bpy.ops.view3d.view_all()
    
    # 添加灯光
    bpy.ops.object.light_add(type='SUN', location=(0, 0, 100))
    sun = bpy.context.active_object
    sun.data.energy = 2
    
    print("\n📊 导入完成！")
    print("提示：STL 文件通常以毫米为单位，可能需要缩放")
    print("选择对象后按 S 键，然后输入 0.001 来转换为米")

def import_single_corne():
    """只导入主要的 Corne 键盘文件"""
    
    # 清空场景
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # 导入主文件
    main_file = "/Users/zoubenjia/Downloads/06-Temp/corne_flat.stl"
    
    if os.path.exists(main_file):
        bpy.ops.import_mesh.stl(filepath=main_file)
        obj = bpy.context.selected_objects[0]
        obj.name = "Corne_Keyboard"
        
        # 缩放到合适大小（STL 通常是毫米，Blender 默认是米）
        obj.scale = (0.001, 0.001, 0.001)
        
        # 应用缩放
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        
        print(f"✅ 成功导入 Corne 键盘模型")
        print(f"   顶点数: {len(obj.data.vertices)}")
        print(f"   面数: {len(obj.data.polygons)}")
    else:
        print(f"❌ 找不到文件: {main_file}")

if __name__ == "__main__":
    # 导入单个文件
    import_single_corne()
    
    # 或导入所有文件
    # import_stl_files()