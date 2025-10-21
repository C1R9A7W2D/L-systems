import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk

class MidpointDisplacementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Midpoint Displacement Visualization")

        self.num_points = 2
        self.roughness = 0.2
        self.iterations = 5

        self.roughness_label = tk.Label(root, text="Roughness:")
        self.roughness_label.pack()
        self.roughness_entry = tk.Entry(root, width=10)
        self.roughness_entry.insert(0, str(self.roughness))
        self.roughness_entry.pack()

        self.iterations_label = tk.Label(root, text="Iterations:")
        self.iterations_label.pack()
        self.iterations_entry = tk.Entry(root, width=10)
        self.iterations_entry.insert(0, str(self.iterations))
        self.iterations_entry.pack()

        self.generate_button = tk.Button(root, text="Generate Terrain", command=self.generate_terrain)
        self.generate_button.pack()

        self.canvas = None

    def midpoint_displacement(self, points, roughness):
        if len(points) < 2:
            return
    
        midpoints = []
        for i in range(len(points) - 1):
            mid = (points[i] + points[i + 1]) / 2
            displacement = np.random.uniform(-roughness, roughness)
            mid += displacement
            midpoints.append(mid)
        
        new_points = []
        for i in range(len(points) - 1):
            new_points.append(points[i])
            new_points.append(midpoints[i])
        new_points.append(points[-1])
                              
        return new_points

    def generate_terrain(self):
        self.num_points = 2
        self.roughness = float(self.roughness_entry.get())
        self.iterations = int(self.iterations_entry.get())

        points = np.linspace(0, 1, self.num_points)
        y_values = np.random.uniform(0, 1, self.num_points)

        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        plt.figure(figsize=(10, 6))

        for i in range(self.iterations):
            self.num_points = self.num_points * 2 - 1
            points = np.linspace(0, 1, self.num_points)
            y_values = self.midpoint_displacement(y_values, self.roughness)
            
            plt.plot(points, y_values, label=f'Итерация {i + 1}')
            self.roughness /= 2

        plt.title('Midpoint Displacement')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.legend()
        plt.grid()

        # Вставка графика в Tkinter
        self.canvas = FigureCanvasTkAgg(plt.gcf(), master=self.root)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = MidpointDisplacementApp(root)
    root.mainloop()
