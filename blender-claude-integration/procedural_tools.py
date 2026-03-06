"""
程序化生成工具集
用于快速创建复杂场景和模型
"""

import bpy
import random
import math

class ProceduralTools:
    """程序化工具类"""
    
    @staticmethod
    def create_forest(tree_count=50, area_size=20):
        """创建低多边形森林"""
        trees = []
        
        for i in range(tree_count):
            # 随机位置
            x = random.uniform(-area_size/2, area_size/2)
            y = random.uniform(-area_size/2, area_size/2)
            
            # 树干
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=8,
                radius=random.uniform(0.2, 0.4),
                depth=random.uniform(2, 4),
                location=(x, y, 1)
            )
            trunk = bpy.context.active_object
            trunk.name = f"Tree_Trunk_{i}"
            
            # 树冠
            crown_height = random.uniform(3, 5)
            bpy.ops.mesh.primitive_cone_add(
                vertices=8,
                radius1=random.uniform(1, 2),
                depth=random.uniform(2, 3),
                location=(x, y, crown_height)
            )
            crown = bpy.context.active_object
            crown.name = f"Tree_Crown_{i}"
            
            # 随机旋转
            crown.rotation_euler[2] = random.uniform(0, math.pi * 2)
            
            trees.append((trunk, crown))
        
        # 创建地面
        bpy.ops.mesh.primitive_plane_add(size=area_size, location=(0, 0, 0))
        ground = bpy.context.active_object
        ground.name = "Forest_Ground"
        
        return trees
    
    @staticmethod
    def create_city_blocks(blocks_x=5, blocks_y=5, block_size=4):
        """创建城市街区"""
        buildings = []
        
        for x in range(blocks_x):
            for y in range(blocks_y):
                # 建筑位置
                pos_x = (x - blocks_x/2) * block_size
                pos_y = (y - blocks_y/2) * block_size
                
                # 随机建筑高度
                height = random.uniform(2, 8)
                
                # 创建建筑
                bpy.ops.mesh.primitive_cube_add(
                    size=1,
                    location=(pos_x, pos_y, height/2)
                )
                building = bpy.context.active_object
                building.name = f"Building_{x}_{y}"
                building.scale = (
                    block_size * 0.8,
                    block_size * 0.8,
                    height
                )
                
                buildings.append(building)
        
        # 创建街道（地面）
        bpy.ops.mesh.primitive_plane_add(
            size=max(blocks_x, blocks_y) * block_size * 1.2,
            location=(0, 0, 0)
        )
        ground = bpy.context.active_object
        ground.name = "City_Ground"
        
        return buildings
    
    @staticmethod
    def create_spiral_stairs(steps=20, radius=2, height=5):
        """创建螺旋楼梯"""
        stairs = []
        
        for i in range(steps):
            angle = (i / steps) * math.pi * 2
            z = (i / steps) * height
            
            x = math.cos(angle) * radius
            y = math.sin(angle) * radius
            
            # 创建台阶
            bpy.ops.mesh.primitive_cube_add(
                size=1,
                location=(x, y, z)
            )
            step = bpy.context.active_object
            step.name = f"Step_{i}"
            step.scale = (0.8, 0.3, 0.1)
            step.rotation_euler[2] = angle
            
            stairs.append(step)
        
        # 中心柱
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.2,
            depth=height,
            location=(0, 0, height/2)
        )
        pillar = bpy.context.active_object
        pillar.name = "Spiral_Pillar"
        
        return stairs, pillar
    
    @staticmethod
    def create_particle_cloud(particle_count=100, cloud_size=5):
        """创建粒子云效果"""
        particles = []
        
        for i in range(particle_count):
            # 球形分布
            theta = random.uniform(0, math.pi)
            phi = random.uniform(0, 2 * math.pi)
            r = random.uniform(0, cloud_size)
            
            x = r * math.sin(theta) * math.cos(phi)
            y = r * math.sin(theta) * math.sin(phi)
            z = r * math.cos(theta) + 3
            
            # 创建粒子（小球）
            bpy.ops.mesh.primitive_ico_sphere_add(
                subdivisions=1,
                location=(x, y, z)
            )
            particle = bpy.context.active_object
            particle.name = f"Particle_{i}"
            
            # 随机大小
            scale = random.uniform(0.05, 0.15)
            particle.scale = (scale, scale, scale)
            
            particles.append(particle)
        
        return particles
    
    @staticmethod
    def create_wave_pattern(rows=10, cols=10, amplitude=1, frequency=1):
        """创建波浪图案"""
        objects = []
        
        for row in range(rows):
            for col in range(cols):
                x = (col - cols/2) * 0.5
                y = (row - rows/2) * 0.5
                
                # 计算波浪高度
                distance = math.sqrt(x**2 + y**2)
                z = amplitude * math.sin(distance * frequency)
                
                # 创建立方体
                bpy.ops.mesh.primitive_cube_add(
                    size=0.4,
                    location=(x, y, z)
                )
                cube = bpy.context.active_object
                cube.name = f"Wave_{row}_{col}"
                
                objects.append(cube)
        
        return objects
    
    @staticmethod
    def create_random_abstract(object_count=30):
        """创建随机抽象艺术"""
        objects = []
        primitives = [
            'cube',
            'sphere',
            'cylinder',
            'cone',
            'torus'
        ]
        
        for i in range(object_count):
            primitive = random.choice(primitives)
            
            # 随机位置
            location = (
                random.uniform(-5, 5),
                random.uniform(-5, 5),
                random.uniform(0, 5)
            )
            
            # 创建基本体
            if primitive == 'cube':
                bpy.ops.mesh.primitive_cube_add(location=location)
            elif primitive == 'sphere':
                bpy.ops.mesh.primitive_uv_sphere_add(location=location)
            elif primitive == 'cylinder':
                bpy.ops.mesh.primitive_cylinder_add(location=location)
            elif primitive == 'cone':
                bpy.ops.mesh.primitive_cone_add(location=location)
            elif primitive == 'torus':
                bpy.ops.mesh.primitive_torus_add(location=location)
            
            obj = bpy.context.active_object
            obj.name = f"Abstract_{primitive}_{i}"
            
            # 随机变换
            obj.scale = (
                random.uniform(0.5, 2),
                random.uniform(0.5, 2),
                random.uniform(0.5, 2)
            )
            obj.rotation_euler = (
                random.uniform(0, math.pi * 2),
                random.uniform(0, math.pi * 2),
                random.uniform(0, math.pi * 2)
            )
            
            objects.append(obj)
        
        return objects

# 演示函数
def demo_procedural():
    """演示程序化生成"""
    # 清空场景
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # 创建森林
    print("创建森林...")
    ProceduralTools.create_forest(tree_count=20, area_size=15)
    
    print("✅ 程序化场景创建完成")

if __name__ == "__main__":
    demo_procedural()