class TimeSavingsEstimator:

    def estimate_savings(self, frequency, avg_duration):
        # Calculate the total time savings per month
        total_seconds_saved = frequency * avg_duration
        hours_saved = total_seconds_saved / 3600  # Convert seconds to hours
        return round(hours_saved, 2)
