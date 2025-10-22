import matplotlib.pyplot as plt
import math
import random
import numpy as np

class LSystem:
    def __init__(self, filename):
        self.axiom = ""
        self.rules = {}
        self.angle = 0
        self.start_angle = 0
        self.step = 1
        self.load_from_file(filename)
        
    def load_from_file(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if line.strip()]
            
        first_line = lines[0].split()
        self.axiom = first_line[0]
        self.angle = float(first_line[1])
        self.start_angle = float(first_line[2])
        
        for line in lines[1:]:
            if '->' in line:
                key, value = line.split('->')
                self.rules[key.strip()] = value.strip()
    
    def generate(self, iterations):
        current = self.axiom
        for _ in range(iterations):
            next_str = ""
            for char in current:
                if char in self.rules:
                    next_str += self.rules[char]
                else:
                    next_str += char
            current = next_str
        return current

class FractalVisualizer:
    def __init__(self, lsystem_file):
        self.lsystem = LSystem(lsystem_file)
    
    def draw_tree(self, iterations=4, output_file="fractal_tree.png"):
        """Рисует фрактальное дерево с изменением толщины и цвета"""
        commands = self.lsystem.generate(iterations)
        
        x, y = 0, 0
        angle = self.lsystem.start_angle
        stack = []
        
        lines = []
        colors = []
        widths = []
        
        base_color = (139/255, 69/255, 19/255)  # Коричневый
        leaf_color = (0/255, 128/255, 0/255)     # Зеленый
        
        for cmd in commands:
            depth = len(stack)
            color_ratio = min(1.0, depth / iterations)
            r = base_color[0] + (leaf_color[0] - base_color[0]) * color_ratio
            g = base_color[1] + (leaf_color[1] - base_color[1]) * color_ratio
            b = base_color[2] + (leaf_color[2] - base_color[2]) * color_ratio
            color = (r, g, b)
            
            width = max(0.5, 3 * (0.7 ** depth))
            
            if cmd == 'F':
                new_x = x + math.cos(math.radians(angle)) * self.lsystem.step
                new_y = y + math.sin(math.radians(angle)) * self.lsystem.step
                lines.append([(x, y), (new_x, new_y)])
                colors.append(color)
                widths.append(width)
                x, y = new_x, new_y
            elif cmd == '+':
                angle += self.lsystem.angle * random.uniform(0.8, 1.2)
            elif cmd == '-':
                angle -= self.lsystem.angle * random.uniform(0.8, 1.2)
            elif cmd == '[':
                stack.append((x, y, angle))
            elif cmd == ']':
                if stack:
                    x, y, angle = stack.pop()
        
        plt.figure(figsize=(10, 8))
        for (start, end), color, width in zip(lines, colors, widths):
            plt.plot([start[0], end[0]], [start[1], end[1]], color=color, linewidth=width)
        
        plt.axis('equal')
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"Фрактальное дерево сохранено в {output_file}")
    
    def draw_koch_curve(self, iterations=4, output_file="koch_curve.png", color="blue", linewidth=2):
        """Рисует кривую Коха"""
        commands = self.lsystem.generate(iterations)
        
        x, y = 0, 0
        angle = self.lsystem.start_angle
        stack = []
        
        lines = []
        
        for cmd in commands:
            if cmd == 'F':
                new_x = x + math.cos(math.radians(angle)) * self.lsystem.step
                new_y = y + math.sin(math.radians(angle)) * self.lsystem.step
                lines.append([(x, y), (new_x, new_y)])
                x, y = new_x, new_y
            elif cmd == '+':
                angle += self.lsystem.angle
            elif cmd == '-':
                angle -= self.lsystem.angle
            elif cmd == '[':
                stack.append((x, y, angle))
            elif cmd == ']':
                if stack:
                    x, y, angle = stack.pop()
        
        plt.figure(figsize=(10, 8))
        for start, end in lines:
            plt.plot([start[0], end[0]], [start[1], end[1]], color=color, linewidth=linewidth)
        
        plt.axis('equal')
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"Кривая Коха сохранена в {output_file}")
    
    def draw_koch_snowflake(self, iterations=4, output_file="koch_snowflake.png", color="purple", linewidth=2):
        """Рисует снежинку Коха - три кривые Коха, образующие замкнутую фигуру"""
        
        commands = self.lsystem.generate(iterations)
        
        all_lines = []
        
        center_x, center_y = 0, 0
        segment_length = self._calculate_segment_length(commands, iterations)
        
        for segment in range(3):
            x, y = center_x, center_y
            angle = 120 * segment  # 0, 120, 240 градусов
            stack = []
            
            lines = []
            
            for cmd in commands:
                if cmd == 'F':
                    new_x = x + math.cos(math.radians(angle)) * self.lsystem.step
                    new_y = y + math.sin(math.radians(angle)) * self.lsystem.step
                    lines.append([(x, y), (new_x, new_y)])
                    x, y = new_x, new_y
                elif cmd == '+':
                    angle += self.lsystem.angle
                elif cmd == '-':
                    angle -= self.lsystem.angle
                elif cmd == '[':
                    stack.append((x, y, angle))
                elif cmd == ']':
                    if stack:
                        x, y, angle = stack.pop()
            
            all_lines.extend(lines)
            
            # Обновляем центр для следующего сегмента
            center_x, center_y = x, y
        
        # Отрисовываем
        plt.figure(figsize=(10, 8))
        for start, end in all_lines:
            plt.plot([start[0], end[0]], [start[1], end[1]], color=color, linewidth=linewidth)
        
        plt.axis('equal')
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"Снежинка Коха сохранена в {output_file}")
    
    def _calculate_segment_length(self, commands, iterations):
        """Вычисляет длину сегмента кривой Коха"""
        # Для кривой Коха длина увеличивается в 4/3 раза на каждой итерации
        # Начальная длина = 1, после n итераций = (4/3)^n
        base_length = 1
        return base_length * (4/3) ** iterations

def create_example_tree_file():
    """Создает пример файла L-системы для дерева"""
    content = """X 25 90
X -> F[+X]F[-X]+X
F -> FF"""
    
    with open("tree_config.txt", "w", encoding="utf-8") as f:
        f.write(content)

def create_koch_curve_file():
    """Создает пример файла L-системы для кривой Коха"""
    content = """F 60 0
F -> F+F--F+F"""
    
    with open("koch_curve_config.txt", "w", encoding="utf-8") as f:
        f.write(content)

def create_koch_snowflake_file():
    """Создает пример файла L-системы для снежинки Коха"""
    # Для снежинки Коха используем ту же L-систему, что и для кривой
    # Но будем рисовать три сегмента, повернутые на 120 градусов
    content = """F 60 0
F -> F+F--F+F"""
    
    with open("koch_snowflake_config.txt", "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    create_example_tree_file()
    create_koch_curve_file()
    create_koch_snowflake_file()
    
    print("Создание фрактальных изображений с помощью matplotlib...")
    
    try:
        # Создаем и рисуем фрактальное дерево
        print("1. Создание фрактального дерева...")
        tree_viz = FractalVisualizer("tree_config.txt")
        tree_viz.draw_tree(iterations=4, output_file="fractal_tree.png")
        
        # Создаем и рисуем кривую Коха
        print("2. Создание кривой Коха...")
        koch_viz = FractalVisualizer("koch_curve_config.txt")
        koch_viz.draw_koch_curve(iterations=4, output_file="koch_curve.png", color="blue", linewidth=2)
        
        # Создаем и рисуем снежинку 
        print("3. Создание снежинки...")
        snowflake_viz = FractalVisualizer("koch_snowflake_config.txt")
        snowflake_viz.draw_koch_snowflake(iterations=3, output_file="koch_snowflake.png", color="purple", linewidth=2)
        
        print("Все фракталы успешно созданы и сохранены в PNG файлы!")
        
    except Exception as e:
        print(f"Произошла ошибка: {e}")