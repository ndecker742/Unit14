'''
lab14_ndecker1.py
This programs graphs my favorite math formuala: a Sin Wave
Nathaniel Decker
06AUG2025
'''

import matplotlib.pyplot as plt
from sin import Sin

wave = Sin()

ind_var, dep_var = wave.create_sin_wave()

plt.style.use('dark_background')
figure, graph = plt.subplots()
graph.scatter(ind_var, dep_var, linewidth=0.5, color ='red')
graph.set_title('Sine Wave', fontsize=24, loc='left')
graph.set_xlabel('Time (sec)', fontsize=14)
graph.set_ylabel('Amplitude', fontsize=14)
graph.tick_params(labelsize=14)
graph.axis([0, 2, -1.1, 1.1])
graph.ticklabel_format(axis='y', style='plain')

plt.show()
