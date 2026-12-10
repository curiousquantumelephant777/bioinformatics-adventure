# You can run this interactive molecular explorer in a Colab notebook with your chosen SMILES string.

# Install Dependencies (Cell #1)
!pip install rdkit py3dmol
____________________
#Run this in Cell #2
____________________
import py3Dmol
from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import AllChem
from rdkit.Chem import Draw
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image
import io

class MoleculePlayground:
    def __init__(self, smiles):
        self.smiles = smiles
        self.molecule = Chem.MolFromSmiles(smiles)
        if self.molecule is None:
            raise ValueError("Invalid SMILES string provided.")

    def show_2d(self):
        """Display the 2D structure of the molecule in the custom Cosmic scheme."""
        # Generate coordinates if not already present
        mol_2d = Chem.Mol(self.molecule)
        AllChem.Compute2DCoords(mol_2d)

        # Initialize a 2D drawer
        drawer = rdMolDraw2D.MolDraw2DCairo(400, 300)
        opts = drawer.drawOptions()

        # Apply cosmic color configuration
        opts.clearBackground = True
        opts.backgroundColour = (0.145, 0.063, 0.267, 1.0) # #251044 Cosmic Plum

        # Map element colors to match the cosmic theme
        opts.updateAtomPalette({
            6: (0.694, 0.0, 0.804, 1.0),   # Carbon: #b100cd
            8: (1.0, 0.616, 0.22, 1.0),    # Oxygen: #FF9D38
            7: (0.941, 0.357, 0.647, 1.0),  # Nitrogen: #F05BA5
            35: (0.522, 0.22, 0.788, 1.0),  # Bromine: #8538C9
            1: (0.855, 0.557, 0.906, 1.0)   # Hydrogen: #da8ee7
        })

        # Draw the molecule
        drawer.DrawMolecule(mol_2d)
        drawer.FinishDrawing()

        # Convert raw binary draw output to an image
        png_data = drawer.GetDrawingText()
        image = Image.open(io.BytesIO(png_data))
        return image

    def show_3d(self):
        """Display the interactive 3D view with the custom color theme."""
        mol_3d = Chem.AddHs(self.molecule)
        AllChem.EmbedMolecule(mol_3d)
        v = py3Dmol.view(data=Chem.MolToMolBlock(mol_3d))
        v.setBackgroundColor('#251044')
        v.addStyle({'elem': 'C'}, {'stick': {'color': '#b100cd'}})
        v.addStyle({'elem': 'O'}, {'stick': {'color': '#FF9D38'}})
        v.addStyle({'elem': 'N'}, {'stick': {'color': '#F05BA5'}})
        v.addStyle({'elem': 'Br'}, {'stick': {'color': '#8538C9', 'scale': 0.3}, 'sphere': {'color': '#8538C9', 'scale': 0.3}})
        v.addStyle({'elem': 'H'}, {'stick': {'color': '#da8ee7'}})
        v.zoomTo()
        return v.show()

    def print_properties(self):
        """Print standard molecular properties."""
        print(f"The molecular weight is {Descriptors.MolWt(self.molecule):.3f} g/mol")
        print("Number of heavy atoms:", Descriptors.HeavyAtomCount(self.molecule))
        print("Number of aromatic rings:", Descriptors.NumAromaticRings(self.molecule))

# --- Demo Usage ---
if __name__ == "__main__":
    playground = MoleculePlayground("COC1=CC(=C(C=C1CCN)OC)Br")
    playground.print_properties()
    playground.show_3d()

____________________
#Run this in Cell #3
____________________

# 🎠✨🪩 Interactive Molecular Playground Web Interface
# Enter a SMILES string below to dynamically view the properties, 2D layout, and custom 3D representation of your molecule.

import base64
import io
from IPython.display import clear_output, display
import ipywidgets as widgets

# Input widget for SMILES
smiles_input = widgets.Text(
    value='COC1=CC(=C(C=C1CCN)OC)Br',
    placeholder='Enter SMILES (e.g., C(=O)O)',
    description='SMILES:',
    disabled=False,
    layout=widgets.Layout(width='100%'),
)

# Button to trigger rendering
render_button = widgets.Button(
    description='Render Molecule',
    disabled=False,
    button_style='',
    tooltip='Click to calculate properties and render 2D & 3D structures',
    icon='flask',
    layout=widgets.Layout(width='100%', margin='10px 0px 0px 0px'),
)
render_button.style.button_color = '#b100cd'
render_button.style.text_color = 'white'

# Outputs with fixed dimensions
output_properties = widgets.Output()
output_2d = widgets.Output(
    layout=widgets.Layout(width='350px', height='300px', overflow='hidden')
)
output_3d = widgets.Output(
    layout=widgets.Layout(width='350px', height='300px', overflow='hidden')
)


def on_render_clicked(b):
  with output_properties:
    clear_output(wait=True)
  with output_2d:
    clear_output(wait=True)
  with output_3d:
    clear_output(wait=True)

  user_smiles = smiles_input.value.strip()
  if not user_smiles:
    with output_properties:
      print('Please enter a valid SMILES string.')
    return

  try:
    playground = MoleculePlayground(user_smiles)

    # Display properties
    with output_properties:
      print('🧬 Molecular Properties:')
      print('------------------------')
      playground.print_properties()

    # Display 2D Image using HTML/base64 so Google Colab respects exact box dimensions
    with output_2d:
      img = playground.show_2d()
      img_byte_arr = io.BytesIO()
      img.save(img_byte_arr, format='PNG')
      b64_str = base64.b64encode(img_byte_arr.getvalue()).decode('utf-8')

      html_img = widgets.HTML(f"""
                <div style="width: 350px; height: 280px; display: flex; align-items: center; justify-content: center; background-color: #251044; border-radius: 4px; overflow: hidden;">
                    <img src="data:image/png;base64,{b64_str}" style="max-width: 100%; max-height: 100%; object-fit: contain;" />
                </div>
            """)
      display(html_img)

    # Display 3D Viewer
    with output_3d:
      mol_3d = Chem.AddHs(playground.molecule)
      AllChem.EmbedMolecule(mol_3d)
      import py3Dmol

      v = py3Dmol.view(data=Chem.MolToMolBlock(mol_3d), width=350, height=280)
      v.setBackgroundColor('#251044')
      v.addStyle({'elem': 'C'}, {'stick': {'color': '#b100cd'}})
      v.addStyle({'elem': 'O'}, {'stick': {'color': '#FF9D38'}})
      v.addStyle({'elem': 'N'}, {'stick': {'color': '#F05BA5'}})
      v.addStyle(
          {'elem': 'Br'},
          {
              'stick': {'color': '#8538C9', 'scale': 0.3},
              'sphere': {'color': '#8538C9', 'scale': 0.3},
          },
      )
      v.addStyle({'elem': 'H'}, {'stick': {'color': '#da8ee7'}})
      v.zoomTo()
      v.spin(True)
      v.show()

  except Exception as e:
    with output_properties:
      print(f'⚠️ Error: Could not render SMILES structure. Details: {e}')


render_button.on_click(on_render_clicked)

card_layout = widgets.Layout(
    border='1px solid #3d1c6f',
    padding='15px',
    margin='10px',
    border_radius='8px',
    background_color='#1c0b35',
    box_shadow='0 4px 8px 0 rgba(0, 0, 0, 0.2)',
)

left_column = widgets.VBox(
    [
        widgets.HTML(
            "<h3 style='color:#FF9D38; font-family:sans-serif;"
            " margin-top:0;'>🌌 Molecular Playground</h3>"
        ),
        smiles_input,
        render_button,
        widgets.HTML(
            "<hr style='border: 0.5px solid #3d1c6f; margin: 15px 0;'>"
        ),
        output_properties,
    ],
    layout=widgets.Layout(flex='1 1 35%', padding='10px'),
)

right_column = widgets.VBox(
    [
        widgets.HTML(
            "<h3 style='color:#F05BA5; font-family:sans-serif;"
            " margin-top:0;'>🔬 Visualizations 🐘</h3>"
        ),
        widgets.HBox(
            [
                widgets.VBox(
                    [
                        widgets.HTML(
                            "<b style='color:#da8ee7; display:block;"
                            " text-align:center; width:100%;"
                            " margin-bottom:10px;'>2D Structure</b>"
                        ),
                        output_2d,
                    ],
                    layout=widgets.Layout(
                        margin='5px', align_items='center', flex='1 1 50%'
                    ),
                ),
                widgets.VBox(
                    [
                        widgets.HTML(
                            "<b style='color:#da8ee7; display:block;"
                            " text-align:center; width:100%;"
                            " margin-bottom:10px;'>3D Model</b>"
                        ),
                        output_3d,
                    ],
                    layout=widgets.Layout(
                        margin='5px', align_items='center', flex='1 1 50%'
                    ),
                ),
            ],
            layout=widgets.Layout(
                justify_content='space-around', align_items='center'
            ),
        ),
    ],
    layout=widgets.Layout(flex='1 1 65%', padding='10px'),
)

dashboard = widgets.HBox([left_column, right_column], layout=card_layout)

display(
    widgets.HTML("""
<style>
    .widget-label { color: #da8ee7 !important; }
    pre { color: #6B4C9A !important; font-family: 'Courier New', monospace; font-weight: bold; }
</style>
""")
)

display(dashboard)
on_render_clicked(None)
# Example: 2CB Wonderland (Example of this tool with 2-CB): 
# https://github.com/curiousquantumelephant777/bioinformatics-adventure/blob/main/2CBWonderland.jpeg


# Designing this has gotten me excited about developing more complex open-source tools to examine things like molecular docking, capsid dynamics, and standing mode patterns in biological systems, all in a beginner-friendly frontend format, with a color scheme that's just as groovy as these aromatic molecules :)

  
