'''
sin.py
This program contains the logic for the sin wave
Nathaniel Decker
06AUG2025
'''
import numpy as np

class Sin:
    '''Manage the values for the sin wave'''
    def __init__(self, amplitude = 1, freq = 1, phi = 0, \
                 duration = 2, sample = 1000):
        '''Initializes the values for the sin wave'''
        self.amplitude = amplitude
        self.freq = freq
        self.phi = phi
        self.duration = duration
        self.sample = sample
    

    def create_sin_wave(self):
        '''Generates time and the amplitude values for the sin wave'''
        time = np.linspace(0, self.duration, self.sample)
        values = self.amplitude * \
        np.sin(2 * np.pi * self.freq * time + self.phi)

        return time, values
        

    
