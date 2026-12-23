# You can run this in Colab to plot the B factor visualization of proteins with data derived from the Protein Data Bank (PDB).

!pip install -q py3Dmol

import py3Dmol

class Bfactorpdbvisual:
# Set up starting data for visual (stores the PDB identifier and background color)
    def __init__(self, pdb_id, background_color='#ffffff'):
        self.pdb_id = pdb_id
        self.background_color = background_color
# Load protein from PDB
        self.view = py3Dmol.view(
            query=f'pdb:{pdb_id}',
            width=800,
            height=600
        )
# Set background color of molecular viewer
        self.view.setBackgroundColor(self.background_color)
# Color the protein according to its B-factor values
        self.view.setStyle({
            'line': {
                'colorscheme': {
                    'prop': 'b',
                    'gradient': 'rwb',
                    'min': 20,
                    'max': 80
                }
            }
        })

        self.view.zoomTo()
        self.view.show()

my_protein = Bfactorpdbvisual(
    pdb_id='6Q2N',
    background_color='#4A0E4E'
)
# This plots the B factor visualization for your chosen PDB id protein (6Q2N represents the Cryo-EM structure of the RET/GFRα1/GDNF extracellular complex here, Reference: (PDB bank website)
# You can change the background color using your chosen hex code. The default is #ffffff (white background). I'm especially excited about using this to compare how different substituted ligands (e.g., antagonists and agonists) affect the 3D structure of these proteins compared to the apo state (like neurotransmitter receptors).
