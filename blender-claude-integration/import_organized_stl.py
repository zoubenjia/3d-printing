"""
从整理好的 STL 目录导入模型到 Blender
"""

import bpy
import os
from pathlib import Path

class STLImporter:
    """STL 文件导入器"""
    
    STL_BASE_DIR = Path.home() / "Documents" / "STL"
    
    @staticmethod
    def clear_scene():
        """清空场景"""
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.object.delete()
    
    @staticmethod
    def import_stl(filepath, name=None, location=(0, 0, 0), scale=0.001):
        """导入单个 STL 文件"""
        if os.path.exists(filepath):
            try:
                bpy.ops.import_mesh.stl(filepath=str(filepath))
                obj = bpy.context.selected_objects[0]
                
                # 设置名称
                if name:
                    obj.name = name
                else:
                    obj.name = Path(filepath).stem
                
                # 设置位置
                obj.location = location
                
                # 缩放（STL 通常是毫米）
                obj.scale = (scale, scale, scale)
                bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
                
                return obj
            except Exception as e:
                print(f"❌ 导入失败 {filepath}: {e}")
                return None
        else:
            print(f"⚠️ 文件不存在: {filepath}")
            return None
    
    @staticmethod
    def import_corne_keyboard():
        """导入 Corne 键盘所有部件"""
        STLImporter.clear_scene()
        
        corne_dir = STLImporter.STL_BASE_DIR / "keyboards" / "corne"
        
        # 导入主体
        main_file = corne_dir / "corne_flat.stl"
        if main_file.exists():
            obj = STLImporter.import_stl(main_file, "Corne_主体")
            print(f"✅ 导入 Corne 主体")
        
        # 导入腕托
        wrist_bottom = corne_dir / "corne手托底.stl"
        if wrist_bottom.exists():
            obj = STLImporter.import_stl(
                wrist_bottom, 
                "Corne_腕托底", 
                location=(0, -150, 0),
                scale=0.001
            )
            print(f"✅ 导入腕托底部")
        
        wrist_top = corne_dir / "corne手托盖子.stl"
        if wrist_top.exists():
            obj = STLImporter.import_stl(
                wrist_top,
                "Corne_腕托盖",
                location=(0, -150, 20),
                scale=0.001
            )
            print(f"✅ 导入腕托盖子")
        
        # 调整视图
        bpy.ops.view3d.view_all()
        
        print("\n📊 Corne 键盘导入完成！")
    
    @staticmethod
    def import_all_keyboards():
        """导入所有键盘模型"""
        STLImporter.clear_scene()
        
        keyboards_dir = STLImporter.STL_BASE_DIR / "keyboards"
        offset_x = 0
        
        for brand_dir in keyboards_dir.iterdir():
            if brand_dir.is_dir():
                print(f"\n📁 导入 {brand_dir.name} 键盘...")
                
                for stl_file in brand_dir.glob("*.stl"):
                    obj = STLImporter.import_stl(
                        stl_file,
                        location=(offset_x, 0, 0),
                        scale=0.001
                    )
                    if obj:
                        print(f"  ✅ {stl_file.name}")
                        offset_x += 200
    
    @staticmethod
    def list_available_models():
        """列出所有可用的 STL 模型"""
        print("\n📚 可用的 STL 模型：")
        print("=" * 50)
        
        for category in STLImporter.STL_BASE_DIR.iterdir():
            if category.is_dir():
                stl_files = list(category.rglob("*.stl"))
                if stl_files:
                    print(f"\n📁 {category.name}:")
                    
                    if category.name == "keyboards":
                        # 按子目录分组
                        for subdir in category.iterdir():
                            if subdir.is_dir():
                                files = list(subdir.glob("*.stl"))
                                if files:
                                    print(f"  └─ {subdir.name}:")
                                    for f in files[:5]:  # 只显示前5个
                                        print(f"      • {f.name}")
                                    if len(files) > 5:
                                        print(f"      ... 还有 {len(files)-5} 个文件")
                    else:
                        # 直接列出文件
                        for f in stl_files[:10]:  # 只显示前10个
                            print(f"  • {f.name}")
                        if len(stl_files) > 10:
                            print(f"  ... 还有 {len(stl_files)-10} 个文件")

# 快速导入函数
def import_corne():
    """快速导入 Corne 键盘"""
    STLImporter.import_corne_keyboard()

def list_models():
    """列出所有模型"""
    STLImporter.list_available_models()

if __name__ == "__main__":
    # 默认导入 Corne 键盘
    import_corne()