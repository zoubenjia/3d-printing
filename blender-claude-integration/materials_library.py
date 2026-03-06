"""
Blender 材质库 - 预定义材质集合
可以在 Claude Desktop 中调用
"""

import bpy

class MaterialLibrary:
    """材质库类"""
    
    @staticmethod
    def create_material(name, settings):
        """创建材质的通用方法"""
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        
        # 应用设置
        for key, value in settings.items():
            if hasattr(bsdf.inputs[key], 'default_value'):
                bsdf.inputs[key].default_value = value
        
        return mat
    
    @staticmethod
    def gold():
        """黄金材质"""
        return MaterialLibrary.create_material("Gold", {
            'Base Color': (1.0, 0.766, 0.336, 1.0),
            'Metallic': 1.0,
            'Roughness': 0.3,
            'IOR': 0.47
        })
    
    @staticmethod
    def silver():
        """银色材质"""
        return MaterialLibrary.create_material("Silver", {
            'Base Color': (0.972, 0.960, 0.915, 1.0),
            'Metallic': 1.0,
            'Roughness': 0.2
        })
    
    @staticmethod
    def glass():
        """玻璃材质"""
        return MaterialLibrary.create_material("Glass", {
            'Base Color': (1.0, 1.0, 1.0, 1.0),
            'Metallic': 0.0,
            'Roughness': 0.0,
            'Transmission': 1.0,
            'IOR': 1.45
        })
    
    @staticmethod
    def plastic(color=(0.5, 0.5, 1.0)):
        """塑料材质"""
        return MaterialLibrary.create_material("Plastic", {
            'Base Color': (*color, 1.0),
            'Metallic': 0.0,
            'Roughness': 0.4,
            'Clearcoat': 0.5,
            'Clearcoat Roughness': 0.03
        })
    
    @staticmethod
    def rubber():
        """橡胶材质"""
        return MaterialLibrary.create_material("Rubber", {
            'Base Color': (0.02, 0.02, 0.02, 1.0),
            'Metallic': 0.0,
            'Roughness': 0.7,
            'Specular': 0.3
        })
    
    @staticmethod
    def emission(color=(1.0, 1.0, 1.0), strength=5.0):
        """发光材质"""
        mat = bpy.data.materials.new(name="Emission")
        mat.use_nodes = True
        
        # 清除默认节点
        mat.node_tree.nodes.clear()
        
        # 添加发光节点
        emission = mat.node_tree.nodes.new(type='ShaderNodeEmission')
        emission.inputs['Color'].default_value = (*color, 1.0)
        emission.inputs['Strength'].default_value = strength
        
        # 添加输出节点
        output = mat.node_tree.nodes.new(type='ShaderNodeOutputMaterial')
        
        # 连接节点
        mat.node_tree.links.new(emission.outputs['Emission'], output.inputs['Surface'])
        
        return mat
    
    @staticmethod
    def wood():
        """木材材质（程序化）"""
        mat = bpy.data.materials.new(name="Wood")
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        
        # 获取 BSDF
        bsdf = nodes["Principled BSDF"]
        
        # 添加木纹纹理
        wood_tex = nodes.new(type='ShaderNodeTexWave')
        wood_tex.wave_type = 'RINGS'
        wood_tex.rings_direction = 'Z'
        wood_tex.wave_profile = 'SIN'
        
        # 添加颜色渐变
        color_ramp = nodes.new(type='ShaderNodeValToRGB')
        color_ramp.color_ramp.elements[0].color = (0.4, 0.2, 0.1, 1.0)
        color_ramp.color_ramp.elements[1].color = (0.6, 0.3, 0.1, 1.0)
        
        # 连接节点
        links.new(wood_tex.outputs['Fac'], color_ramp.inputs['Fac'])
        links.new(color_ramp.outputs['Color'], bsdf.inputs['Base Color'])
        
        # 设置 BSDF 参数
        bsdf.inputs['Roughness'].default_value = 0.7
        
        return mat
    
    @staticmethod
    def marble():
        """大理石材质（程序化）"""
        mat = bpy.data.materials.new(name="Marble")
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        
        bsdf = nodes["Principled BSDF"]
        
        # 添加噪波纹理
        noise1 = nodes.new(type='ShaderNodeTexNoise')
        noise1.inputs['Scale'].default_value = 5.0
        noise1.inputs['Detail'].default_value = 2.0
        
        noise2 = nodes.new(type='ShaderNodeTexNoise')
        noise2.inputs['Scale'].default_value = 10.0
        noise2.inputs['Detail'].default_value = 5.0
        
        # 混合
        mix = nodes.new(type='ShaderNodeMixRGB')
        mix.blend_type = 'ADD'
        mix.inputs['Fac'].default_value = 0.5
        
        # 颜色渐变
        color_ramp = nodes.new(type='ShaderNodeValToRGB')
        color_ramp.color_ramp.elements[0].color = (0.9, 0.9, 0.9, 1.0)
        color_ramp.color_ramp.elements[1].color = (0.3, 0.3, 0.3, 1.0)
        
        # 连接
        links.new(noise1.outputs['Fac'], mix.inputs['Color1'])
        links.new(noise2.outputs['Fac'], mix.inputs['Color2'])
        links.new(mix.outputs['Color'], color_ramp.inputs['Fac'])
        links.new(color_ramp.outputs['Color'], bsdf.inputs['Base Color'])
        
        bsdf.inputs['Roughness'].default_value = 0.1
        
        return mat

# 示例使用
def demo_materials():
    """演示所有材质"""
    import math
    
    # 清空场景
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    materials = [
        ('Gold', MaterialLibrary.gold()),
        ('Silver', MaterialLibrary.silver()),
        ('Glass', MaterialLibrary.glass()),
        ('Plastic', MaterialLibrary.plastic()),
        ('Rubber', MaterialLibrary.rubber()),
        ('Emission', MaterialLibrary.emission((0, 1, 1), 10)),
        ('Wood', MaterialLibrary.wood()),
        ('Marble', MaterialLibrary.marble())
    ]
    
    # 创建球体展示材质
    for i, (name, mat) in enumerate(materials):
        angle = (2 * math.pi / len(materials)) * i
        x = math.cos(angle) * 3
        y = math.sin(angle) * 3
        
        bpy.ops.mesh.primitive_uv_sphere_add(location=(x, y, 1))
        sphere = bpy.context.active_object
        sphere.name = f"Material_{name}"
        sphere.data.materials.append(mat)
    
    # 添加地板
    bpy.ops.mesh.primitive_plane_add(size=15, location=(0, 0, 0))
    
    # 添加灯光
    bpy.ops.object.light_add(type='AREA', location=(0, 0, 5))
    light = bpy.context.active_object
    light.data.energy = 500
    light.data.size = 10
    
    print(f"✅ 创建了 {len(materials)} 个材质演示")

if __name__ == "__main__":
    demo_materials()