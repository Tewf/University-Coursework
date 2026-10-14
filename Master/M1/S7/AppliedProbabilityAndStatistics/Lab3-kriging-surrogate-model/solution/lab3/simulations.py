"""The table of EnergyPlus runs: its column groups, loading it, and ranking inputs by correlation."""
import pandas as pd

DECISION_VARIABLES = [
    "ConcreteThickness~Value", "GlassWoolThickness~Value", "BuildingOrientation~Value",
    "Change_temperature~Consigne_Base", "Change_temperature~Consigne_Reduit",
    "Change_temperature~Consigne_Reduit_Long",
]
UNCERTAIN_VARIABLES = ["Climate_change~EPWFile", "Infiltration~AirFlowRate"]
INPUTS = DECISION_VARIABLES + UNCERTAIN_VARIABLES
OUTPUTS = ["Life_Cycle_Cost", "Life_Cycle_Assessment", "Thermal_Comfort"]


def load_simulations(path):
    """Return the runs stored at `path` as a DataFrame, one row per simulation, inputs and outputs as columns.

    Raises ValueError if a column of INPUTS or OUTPUTS is missing or a value is missing.
    """
    frame = pd.read_csv(path, index_col=0)
    absent = [column for column in INPUTS + OUTPUTS if column not in frame.columns]
    if absent:
        raise ValueError(f"columns missing from {path}: {absent}")
    if frame[INPUTS + OUTPUTS].isna().any().any():
        raise ValueError(f"{path} has missing values")
    return frame


def correlations_with(frame, target, inputs=INPUTS):
    """Return the Pearson correlation of each column of `inputs` with `target`, sorted by absolute value, largest first."""
    correlations = frame[inputs].corrwith(frame[target])
    return correlations.sort_values(key=abs, ascending=False)


def most_correlated_inputs(frame, target, count=2, inputs=INPUTS):
    """Return the names of the `count` columns of `inputs` most correlated with `target`, in absolute value."""
    return correlations_with(frame, target, inputs).index[:count].tolist()
