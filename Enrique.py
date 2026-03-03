class octagon:
    def __init__(
            self,
            length:int
        ):
        self._length = length
        self._k = 1 + (2**0.5)
        self._ang = 5 * 3.141592 / 4
    def perim(self):
        return self._length * 8
    def area(self):
        return 2 * self._k * self._length**2
    def vpiskar(self):
        return (self._length * self._k) / 2
    def opiskar(self):
        return self._length / (2 * (2**0.5)**0.5)
    def vpiskaa(self):
        return ((self._length * self._k) / 2) ** 2 * 3.141592
    def opiskaa(self):
        return (self._length / (2 * (2**0.5)**0.5))**2 * 3.141592
    def figuras(self):
        import matplotlib.pyplot as plt
        import numpy as np

        R = self._length/2 * (4 + 2 * (2)**0.5)**0.5
        angles = np.linspace(0, 2 * 3.141592, 9) + 3.141592/8

        r = self._length/2 * (1 + (2)**0.5)
        circle_angles = np.linspace(0, 2 * 3.141592, 100)

        x = R * np.cos(angles)
        y = R * np.sin(angles)
        
        plt.figure(figsize=(6, 6))
        plt.plot(R * np.cos(circle_angles), R * np.sin(circle_angles), 'r--', lw=1)
        plt.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), 'g--', lw=1)
        plt.plot(x, y, 'b-o', lw=2)
        plt.show()