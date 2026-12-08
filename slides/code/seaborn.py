import pandas as pd
import seaborn as sns

titanic = pd.read_csv("../exercises/exercise1/titanic_dataset.csv")
sns.pairplot(titanic, vars=["Age", "Fare"], hue="Survived")
