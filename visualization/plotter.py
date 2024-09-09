import matplotlib.pyplot as plt


class Plotter:
    def __init__(self):
        self.fig, self.ax = plt.subplots()

    def create_plot(self, data, x_label, y_label, title):
        self.ax.plot(data)
        self.ax.set_xlabel(x_label)
        self.ax.set_ylabel(y_label)
        self.ax.set_title(title)

    def show_plot(self):
        plt.show()
