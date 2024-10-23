import matplotlib.pyplot as plt


class Plotter:
    def __init__(self, data):
        self.data = data

    def plot(self):
        plt.figure()
        plt.plot(self.data['x'], self.data['y'])
        plt.xlabel(self.data['xlabel'])
        plt.ylabel(self.data['ylabel'])
        plt.title(self.data['title'])
        plt.xlim(min(self.data['x']), max(self.data['x']))
        plt.ylim(min(self.data['y']), max(self.data['y']))
        plt.show()
