import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Button

class BezierCurveMatplotlib:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(12, 8))
        self.fig.suptitle("Составная кубическая кривая Безье", fontsize=14)
        
        self.control_points = []
        self.selected_point = None
        self.dragging = False
        
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 10)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        
        self.create_buttons()
        
        self.fig.canvas.mpl_connect('button_press_event', self.on_click)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release)
        
        self.update_plot()
    
    def create_buttons(self):
        ax_clear = plt.axes([0.85, 0.02, 0.1, 0.04])
        self.btn_clear = Button(ax_clear, 'Очистить')
        self.btn_clear.on_clicked(self.clear_points)
    
    def bernstein_poly(self, i, n, t):
        from math import comb
        return comb(n, i) * (t ** i) * ((1 - t) ** (n - i))
    
    def bezier_curve(self, points, num_points=100):
        n = len(points) - 1
        curve = []
        
        for t in np.linspace(0, 1, num_points):
            point = np.zeros(2)
            for i, p in enumerate(points):
                bern = self.bernstein_poly(i, n, t)
                point += np.array(p) * bern
            curve.append(point)
        
        return np.array(curve)
    
    def composite_bezier_curve(self):
        if len(self.control_points) < 4:
            return []
        
        composite_curve = []
        
        for i in range(0, len(self.control_points) - 3, 3):
            segment_points = self.control_points[i:i+4]
            segment_curve = self.bezier_curve(segment_points)
            composite_curve.extend(segment_curve)
        
        return np.array(composite_curve)
    
    def find_nearest_point(self, x, y, threshold=0.3):
        for i, point in enumerate(self.control_points):
            distance = np.sqrt((point[0] - x) ** 2 + (point[1] - y) ** 2)
            if distance < threshold:
                return i
        return None
    
    def on_click(self, event):
        if event.inaxes != self.ax:
            return
        
        if event.button == 1:  
            point_index = self.find_nearest_point(event.xdata, event.ydata)
            if point_index is not None:
                self.selected_point = point_index
                self.dragging = True
            else:
                self.control_points.append([event.xdata, event.ydata])
                self.update_plot()
        
        elif event.button == 3:
            point_index = self.find_nearest_point(event.xdata, event.ydata)
            if point_index is not None:
                self.control_points.pop(point_index)
                self.update_plot()
    
    def on_motion(self, event):
        if event.inaxes != self.ax or not self.dragging:
            return
        
        if self.selected_point is not None and event.xdata is not None and event.ydata is not None:
            self.control_points[self.selected_point] = [event.xdata, event.ydata]
            self.update_plot()
    
    def on_release(self, event):
        self.dragging = False
        self.selected_point = None
    
    def clear_points(self, event=None):
        self.control_points = []
        self.update_plot()
    
    def update_plot(self):
        self.ax.clear()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 10)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3)
        self.ax.set_title(f"Точек: {len(self.control_points)}, Сегментов: {(len(self.control_points)-1)//3 if len(self.control_points) >= 4 else 0}")

        if len(self.control_points) > 0:
            points = np.array(self.control_points)
            self.ax.plot(points[:, 0], points[:, 1], 'o-', color='red', 
                        markersize=6, linewidth=1, alpha=0.7, label='Контрольный полигон')
            
            for i, (x, y) in enumerate(points):
                self.ax.annotate(f'P{i}', (x, y), xytext=(5, 5), 
                               textcoords='offset points', fontsize=10)
        
        if len(self.control_points) >= 4:
            curve = self.composite_bezier_curve()
            if len(curve) > 0:
                self.ax.plot(curve[:, 0], curve[:, 1], 'b-', 
                           linewidth=3, alpha=0.8, label='Кривая Безье')
        
        self.ax.legend()
        self.fig.canvas.draw()
    
    def show(self):
        plt.show()

if __name__ == "__main__":
    app = BezierCurveMatplotlib()
    app.show()