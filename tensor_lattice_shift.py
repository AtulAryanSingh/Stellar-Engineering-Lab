import numpy as np

class PhononicLatticeNode:
    def __init__(self, node_id):
        self.node_id = node_id
        # A 3x3 Identity matrix representing the default, un-shifted physical lattice
        self.lattice_structure = np.eye(3) 
        self.survival_probability = 100.0

    def process_incoming_wave(self, stress_tensor):
        """
        Receives the 3D Cauchy Stress Tensor of the incoming solar flare.
        Executes Tensor Calculus to find the path of least resistance.
        """
        print(f"\n[NODE {self.node_id}] WARNING: INCOMING PLASMA STRESS TENSOR DETECTED")
        print(np.round(stress_tensor, 2))

        # 1. TENSOR CALCULUS: Calculate Eigenvalues and Eigenvectors
        # This isolates the primary trajectories of the blast
        eigenvalues, eigenvectors = np.linalg.eig(stress_tensor)

        # 2. Identify the Primary Threat (The largest eigenvalue)
        primary_threat_index = np.argmax(np.abs(eigenvalues))
        primary_eigenvector = eigenvectors[:, primary_threat_index]
        
        print(f"\n[NODE {self.node_id}] CALCULATION COMPLETE:")
        print(f"-> Primary Trajectory Vector: {np.round(primary_eigenvector, 3)}")
        print(f"-> Threat Magnitude: {round(eigenvalues[primary_threat_index], 2)} Terajoules")

        # 3. ACTUATE LATTICE: Shift physical structure to align with the threat
        self.align_lattice(primary_eigenvector)

    def align_lattice(self, target_vector):
        """
        Computes the rotation tensor required to align the node's internal
        empty channels with the incoming blast wave.
        """
        # For simulation, we define the node's main "empty channel" as the Z-axis [0, 0, 1]
        default_channel = np.array([0, 0, 1])
        
        # Calculate the cross product to find the axis of rotation
        rotation_axis = np.cross(default_channel, target_vector)
        axis_length = np.linalg.norm(rotation_axis)

        if axis_length < 1e-6:
            print(f"[NODE {self.node_id}] LATTICE ALREADY ALIGNED. BRACING FOR IMPACT.")
        else:
            # Normalize the rotation axis
            rotation_axis = rotation_axis / axis_length
            # Calculate the angle of rotation required
            angle = np.arccos(np.dot(default_channel, target_vector))
            
            print(f"[NODE {self.node_id}] ACTUATING LATTICE SHIFT: Rotating {round(np.degrees(angle), 1)} degrees.")
            
            # Update lattice structure (Simulation of the physical shift)
            self.lattice_structure = target_vector
            self.survival_probability = 99.9

        print(f"[NODE {self.node_id}] STATUS: GHOST MODE ENGAGED. SURVIVAL PROBABILITY: {self.survival_probability}%")

# --- EXECUTE STAGE 2: TENSOR LATTICE SHIFT ---
node = PhononicLatticeNode(node_id="ALPHA-77")

# Simulate a chaotic, off-axis solar flare hitting the node (a symmetric 3x3 stress tensor)
# This represents immense pressure coming from multiple angles simultaneously
solar_flare_tensor = np.array([
    [45.0, 12.5, -8.2],
    [12.5, 88.0, 15.0],
    [-8.2, 15.0, 33.0]
])

# Pass the tensor into the node's AI
node.process_incoming_wave(solar_flare_tensor)
