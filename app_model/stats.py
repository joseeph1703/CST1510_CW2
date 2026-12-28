class CovidStats:
    def __init__(self, df):
        self.df = df

    def total_cases(self):
        return self.df["cases"].sum()

    def total_deaths(self):
        return self.df["deaths"].sum()

    def death_rate(self):
        if self.total_cases() == 0:
            return 0
        return self.total_deaths() / self.total_cases() * 100