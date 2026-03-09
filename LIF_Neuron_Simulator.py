import numpy as np

# Computational Neuroscience: Leaky Integrate-and-Fire (LIF) Model
# Written by: N.I.M_01

def simulate_neuron(input_current, duration=100, threshold=1.0, resistance=10.0, time_constant=10.0):
    v = 0.0  
    dt = 0.1 
    voltage_history = []
    spikes = 0

    for t in range(int(duration / dt)):
        # Membrane potential dynamics
        dv = (-(v) + resistance * input_current) * (dt / time_constant)
        v += dv
        
        # Spike mechanism
        if v >= threshold:
            v = 0.0  
            spikes += 1
            voltage_history.append(2.0) 
        else:
            voltage_history.append(v)
            
    return spikes, voltage_history

# Execution
if __name__ == "__main__":
    current_in = 0.15 
    total_spikes, history = simulate_neuron(current_in)

    print(f"Simulation Complete!")
    print(f"Total Neuron Spikes: {total_spikes}")
  
