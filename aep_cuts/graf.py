import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Create the DataFrame ---
# The provided data is in a string format, so we'll parse it into a DataFrame
from io import StringIO

data = """political_party,jobs,population,division
ALIANȚA DREAPTA UNITĂ USR - PMP - FORȚA DREPTEI,34.0,33516.0,1.0144408640649243
AUR,-21.0,101106.0,-0.20770280695507684
BSR,-4.0,2654.0,-1.5071590052750565
FCM-MPE,-4.0,2166.0,-1.8467220683287164
FDGR,-83.0,642150.0,-0.1292532897298139
FORȚA DREPTEI - PMP,-3.0,2461.0,-1.219016659894352
IB-USR-PNL,5.0,9304.0,0.5374032674118658
Independent,-542.0,513856.0,-1.0547702079960144
PNL,-1589.5,13577947.0,-0.11706482577962633
PPR,7.0,4019.0,1.7417267977108732
PR PRO-EUROPA,-4.0,3376.0,-1.1848341232227488
PSD-PNL,-557.0,1809817.0,-0.3077659232950072
PSD-PRO ROMÂNIA,-8.0,7190.0,-1.1126564673157162
PSD-PUSL,-38.0,45571.0,-0.8338636413508591
PSD,-5965.5,21180758.0,-0.2816471440729364
PUSL,162.0,306354.0,0.5288000156681486
Partidul Ecologist Român,1.0,4657.0,0.21473051320592657
REPERREPER,4.0,15007.0,0.2665422802692077
ROMÂNIA ÎN ACȚIUNE,-1.0,2253.0,-0.44385264092321347
UCMUCMUCMUCM,-15.0,25466.0,-0.5890206549909683
UDMR,-625.0,2518284.0,-0.24818487509748702
UDSCR,7.0,1042.0,6.717850287907869
UIPS-FORȚA DREPTEI,80.0,31784.0,2.5169896803423106
USR - PMP - FORȚA DREPTEI - UDMR,-178.0,302980.0,-0.5874975245890818
USR - PMP - FORȚA DREPTEI,96.0,374224.0,0.25653084783445207
USR,-24.0,33714.0,-0.7118704395799964
UUR,-4.0,3200.0,-1.25
"""

df = pd.read_csv(StringIO(data))

# --- 2. Create the color list based on 'jobs' column ---
# A list comprehension is a very Pythonic way to do this
colors = ['green' if x > 0 else 'red' for x in df['jobs']]

# --- 3. Create the plot ---
plt.figure(figsize=(14, 8)) # Set the size of the graph for better readability
plt.bar(df['political_party'], df['jobs'], color=colors)

# --- 4. Customize the graph for better readability ---
plt.title('Diferența de locuri de muncă în funcție de partid', fontsize=16)
plt.xlabel('Partid Politic', fontsize=12)
plt.ylabel('Diferența de locuri de muncă', fontsize=12)
plt.xticks(rotation=90, ha='right', fontsize=10) # Rotate labels to prevent overlap
plt.grid(axis='y', linestyle='--', alpha=0.7) # Add a horizontal grid for easy comparison
plt.tight_layout() # Adjust layout to make sure everything fits
plt.show()